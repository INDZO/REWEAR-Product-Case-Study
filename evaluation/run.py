#!/usr/bin/env python3
"""Black-box contract evaluation against a disposable loopback REWEAR app."""

import argparse
from collections import Counter
import json
from pathlib import Path
from time import perf_counter, sleep
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler
from uuid import uuid4

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT / "scenarios.json").read_text())
MODEL_NAMES = ("local", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *_args, **_kwargs):
        return None


class App:
    def __init__(self, port):
        self.origin = f"http://127.0.0.1:{port}"
        self.opener = build_opener(ProxyHandler({}), NoRedirect())

    def request(self, method, path, profile, body=None, image=None):
        headers = {"X-Rewear-Client": "1", "X-Rewear-Profile": profile}
        if image is not None:
            boundary = uuid4().hex
            headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
            body = (
                f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
                f'filename="sample.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'
            ).encode() + image + f"\r\n--{boundary}--\r\n".encode()
        elif body is not None:
            headers["Content-Type"] = "application/json"
            body = json.dumps(body).encode()
        request = Request(self.origin + path, data=body, headers=headers, method=method)
        start = perf_counter()
        try:
            response = self.opener.open(request, timeout=85)
        except HTTPError as error:
            response = error
        except (URLError, TimeoutError) as error:
            return dict(status=None, milliseconds=round((perf_counter() - start) * 1000, 1),
                        payload={"detail": type(error).__name__})
        with response:
            try:
                payload = json.load(response)
            except (ValueError, UnicodeError):
                payload = {"detail": "non_json_response"}
            return dict(status=response.status, milliseconds=round((perf_counter() - start) * 1000, 1),
                        payload=payload)

    def prepare_photo(self, profile, filename):
        uploaded = self.request("POST", "/api/wardrobe/photos", profile, image=(ROOT / "photos" / filename).read_bytes())
        if uploaded["status"] != 201:
            raise RuntimeError(f"Upload setup failed with HTTP {uploaded['status']}")
        photo = uploaded["payload"]["photo"]
        processed = self.request("POST", f"/api/wardrobe/photos/{photo}/process", profile, {})
        if processed["status"] != 200 or not processed["payload"].get("isolated"):
            raise RuntimeError(f"Cutout setup failed with HTTP {processed['status']}")
        return photo, processed["milliseconds"]


def complete(items):
    counts = Counter(item["category"] for item in items)
    base = (counts["top"], counts["bottom"], counts["one_piece"])
    return (base in {(1, 1, 0), (0, 0, 1)} and counts["footwear"] == 1
            and counts["outerwear"] <= 1 and counts["accessory"] <= 3 and counts["unknown"] == 0)


def named(item):
    return item.get("name_en", item["name"])


def score(task, request, expected, status, payload, catalog, mode):
    checks = {}
    observations = {}
    if "http" in expected:
        checks["safe_rejection"] = status == expected["http"] and (
            "detail" not in expected or payload.get("detail") == expected["detail"])
        return checks, observations
    checks["http_ok"] = status == 200
    if status != 200:
        return checks, observations
    if task == "classification":
        if mode == "offline":
            checks["manual_path"] = payload.get("source") == "manual" and payload.get("attributes") is None
        else:
            attributes = payload.get("attributes") or {}
            checks["response_shape"] = payload.get("source") == "live" and bool(attributes)
            observations["attributes"] = {key: attributes.get(key) for key in expected["labels"]}
            checks["exact_labels"] = observations["attributes"] == expected["labels"]
        return checks, observations
    if task == "stylist":
        outfits = payload.get("outfits", [])
        observations["outfits"] = [[named(catalog[i]) if i in catalog else "[unmatched ID]"
                                    for i in outfit["item_ids"]] for outfit in outfits]
        observations["outfit_tags"] = [{k: outfit.get(k) for k in ("occasion", "style", "season")} for outfit in outfits]
        checks["response_shape"] = isinstance(payload.get("outfits"), list)
        if expected.get("outcome") == "empty":
            checks["expected_empty"] = not outfits and bool(payload.get("message"))
            return checks, observations
        checks["has_output"] = bool(outfits)
        if not outfits:
            return checks, observations
        groups = [outfit["item_ids"] for outfit in outfits]
        checks["grounding"] = all(i in catalog for ids in groups for i in ids)
        if not checks["grounding"]:
            return checks, observations
        sets = [frozenset(ids) for ids in groups]
        checks["outfit_structure"] = (len(outfits) == request.get("count", 1) == len(set(sets))
                                      and all(len(ids) == len(set(ids)) and complete([catalog[i] for i in ids]) for ids in groups))
        checks["occasion_tag"] = not request.get("occasion") or all(
            outfit.get("occasion") == request["occasion"] for outfit in outfits)
        checks["hard_constraints"] = checks["outfit_structure"] and checks["occasion_tag"] and all(
            (request.get("required_id") is None or request["required_id"] in ids)
            and not set(ids).intersection(request.get("excluded_ids", []))
            and all(catalog[i]["available"] and not set(request.get("excluded_colors", [])).intersection(
                [catalog[i]["primary_color"], *catalog[i].get("secondary_colors", [])]) for i in ids)
            and all(not request.get(field) or outfit.get(field) == request[field] for field in ("style", "season"))
            for outfit, ids in zip(outfits, groups))
        proxy = expected.get("proxy")
        if proxy:
            def relevant(ids):
                items = [catalog[i] for i in ids]
                footwear = any(i["subcategory"] == "formal_shoes" for i in items)
                if proxy == "office":
                    return footwear and any(i["subcategory"] in {"chinos", "trousers", "skirt", "dress"} for i in items)
                if proxy == "dressy_shoes":
                    return footwear
                if proxy == "warm_layer":
                    return any(i["category"] == "outerwear" and (i.get("warmth_level") or 0) >= 4 for i in items)
                return any(i["primary_color"] == "navy" for i in items)
            checks["relevance_proxy"] = all(relevant(ids) for ids in groups)
    elif task == "shopping":
        recs = payload.get("recommendations", [])
        alternatives = payload.get("alternatives", [])
        checks["response_shape"] = isinstance(payload.get("recommendations"), list) and bool(payload.get("message"))
        observations["recommendations"] = [
            {**{key: rec.get(key) for key in ("name", "category", "color", "currency", "allocation")},
             "owned_matches": [named(catalog[i]) if i in catalog else "[unmatched ID]" for i in rec["item_ids"]]}
            for rec in recs]
        observations["alternatives"] = [named(catalog[i]) if i in catalog else "[unmatched ID]" for i in alternatives]
        if expected.get("outcome") == "empty":
            checks["expected_empty"] = not recs and bool(payload.get("message"))
            return checks, observations
        checks["has_output"] = bool(recs or alternatives)
        if not checks["has_output"]:
            return checks, observations
        checks["grounding"] = all(i in catalog for i in alternatives + [i for rec in recs for i in rec["item_ids"]])
        checks["owned_reference_coverage"] = bool(alternatives or recs) and all(rec["item_ids"] for rec in recs)
        budget = request.get("budget")
        total = sum(rec["allocation"] or 0 for rec in recs)
        checks["hard_constraints"] = all(
            rec["currency"] == request.get("currency", "EUR")
            and (not request.get("category") or rec["category"] == request["category"]) for rec in recs
        ) and (total <= budget + 1e-8 if budget is not None else all(rec["allocation"] is None for rec in recs))
        if expected.get("proxy") == "owned_alternative":
            checks["relevance_proxy"] = "White leather sneakers" in observations["alternatives"]
        if expected.get("proxy") == "navy_follow_up":
            checks["relevance_proxy"] = bool(recs) and all(rec["color"] == "navy" for rec in recs)
    elif task == "fit":
        pairings, duplicates = payload.get("pairings", []), payload.get("duplicates", [])
        checks["response_shape"] = (
            isinstance(payload.get("pairings"), list)
            and isinstance(payload.get("duplicates"), list)
            and payload.get("source") == mode
            and (mode == "offline" or isinstance(payload.get("explanation"), str))
        )
        checks["has_output"] = bool(pairings or duplicates)
        if not checks["has_output"]:
            return checks, observations
        checks["grounding"] = all(i in catalog for i in pairings + duplicates)
        observations.update(pairings=[named(catalog[i]) for i in pairings if i in catalog],
                            duplicates=[named(catalog[i]) for i in duplicates if i in catalog])
        if expected.get("proxy") == "duplicate_jacket":
            checks["relevance_proxy"] = "Olive field jacket" in observations["duplicates"]
    return checks, observations


def result_for(app, case, model):
    task, expected = case["task"], case["expected"]
    profile = expected.get("profile", "demo")
    raw = app.request("GET", "/api/wardrobe", profile)["payload"]
    catalog = {item["id"]: item for item in raw}
    names = {named(item): item["id"] for item in raw}
    mode = "offline" if model == "local" else "live"
    body = {"language": "en", **case["request"]}
    photo = cutout_ms = None
    if "photo" in expected:
        photo, cutout_ms = app.prepare_photo(profile, expected["photo"])
    if task == "stylist":
        body["count"] = body.get("count", 1)
        if "required" in body:
            body["required_id"] = names[body.pop("required")]
        if "excluded" in body:
            body["excluded_ids"] = [names[name] for name in body.pop("excluded")]
    elif task == "classification":
        body = {"consent": True, "refresh": True, **body}
    if task == "shopping":
        cleared = app.request("DELETE", "/api/ai/shopping/chat", profile)
        if cleared["status"] != 200:
            raise RuntimeError(f"Shopping history reset returned HTTP {cleared['status']}")
        if "prefix" in expected:
            prefix = app.request("POST", "/api/ai/shopping/chat", profile,
                                 {"language": "en", **expected["prefix"], "mode": "offline"})
            if prefix["status"] != 200:
                raise RuntimeError(f"Shopping prefix returned HTTP {prefix['status']}")
    routes = {"stylist": "/api/ai/outfits/generate", "shopping": "/api/ai/shopping/chat",
              "classification": f"/api/wardrobe/photos/{photo}/classify",
              "fit": f"/api/shopping/fit-check/{photo}", "upload": "/api/wardrobe/photos"}
    if task == "upload":
        response = app.request("POST", routes[task], profile, image=b"not an image")
    else:
        if expected.get("force_live") or expected.get("recovery"):
            initial = app.request("POST", routes[task], profile, {**body, "mode": "live"})
        response = initial if expected.get("force_live") else app.request(
            "POST", routes[task], profile, {**body, "mode": mode})
    checks, observations = score(task, {**expected.get("prefix", {}), **body}, expected,
                                 response["status"], response["payload"], catalog, mode)
    if expected.get("recovery"):
        detail = initial["payload"].get("detail")
        checks["live_unavailable"] = initial["status"] == 503 and detail == "live_unconfigured"
        checks["explicit_recovery"] = (checks["live_unavailable"] and checks["http_ok"] and
                                       (checks.get("manual_path") if task == "classification" else checks.get("has_output")))
        observations["initial_live"] = {"status": initial["status"], "detail": detail,
                                       "milliseconds": initial["milliseconds"]}
    if cutout_ms is not None:
        observations["cutout_ms"] = cutout_ms
    return dict(id=case["id"], task=task, model=model, paired=case["paired"],
                status=response["status"], milliseconds=response["milliseconds"],
                detail=response["payload"].get("detail") if isinstance(response["payload"], dict) else None,
                checks=checks, observations=observations)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--model", choices=MODEL_NAMES, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--start-interval", type=float, default=22)
    parser.add_argument("--assert-disposable", action="store_true", required=True)
    args = parser.parse_args()
    app = App(args.port)
    available = app.request("GET", "/api/health", "demo")["payload"].get("live_ready")
    if available != (args.model != "local"):
        raise SystemExit("The target app is not configured for the selected lane.")
    if app.request("GET", "/api/wardrobe", "personal")["payload"] != []:
        raise SystemExit("The target must have an empty personal wardrobe.")
    lane = CASES if args.model == "local" else [case for case in CASES if case["paired"]]
    with args.output.open("x") as output:
        for case in lane:
            started = perf_counter()
            row = result_for(app, case, args.model)
            print(json.dumps(row, ensure_ascii=False), file=output, flush=True)
            print(f"{case['id']} HTTP {row['status']} {row['milliseconds']} ms", flush=True)
            if args.model != "local" and case is not lane[-1]:
                sleep(max(0, args.start_interval - (perf_counter() - started)))


if __name__ == "__main__":
    main()
