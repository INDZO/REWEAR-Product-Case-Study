# AI evaluation

## Decision and objective

Can REWEAR produce usable recommendations from the active wardrobe quickly enough for a real occasion, and can users keep going when live AI fails? The benchmark compares two Gemini models through the application and measures the deterministic baseline on the same applicable requests. Its purpose is to guide pilot readiness and model selection.

**Keep Gemini 3.5 Flash-Lite as the provisional live model for the pilot and preserve Local Rules for recovery.** Both models returned usable results on 12 of 14 paired scenarios and missed the 90% gate. Gemini 3.5 had the lower observed median and met the latency gate in this run. Local Rules returned usable output on all ten paired recommendation cases, though it met fewer of the relevance proxies.

## Method and dataset

The [frozen protocol](../evaluation/protocol.md) and [scenario file](../evaluation/scenarios.json) define 39 synthetic cases, including 12 outfit requests, eight shopping requests, three purchase checks, six classification fixtures, six invalid inputs and four recovery scenarios. Each Gemini model ran the same 14 positive cases. Local Rules and manual classification ran all 39. The paired set has five outfit cases, four shopping cases, one purchase check and four image classifications. [Wardrobe fixture](../evaluation/wardrobe.json) · [Synthetic photos](../evaluation/photos)

Each lane ran against a fresh loopback app with its own SQLite database, seeded synthetic wardrobe and warmed local cutout model. Both live lanes used the same backend, supported model settings and fixture semantics. Synthetic record IDs and timestamps were generated independently. The shopping follow-up used an identical Local Rules exchange to seed its history. Alternate-model retries were disabled so each result belonged to the selected model. The app could still retry the same model on a transient error. Classification bypassed its result cache, and the measured request duration excludes photo setup, segmentation and shopping history preparation. [Execution and reproduction](../evaluation/README.md)

## Rubric and acceptance gates

**Usable response** means HTTP 200 with at least one recommendation or owned alternative for the paired recommendation scenarios, or a valid classification payload for live classification. The local equivalent of classification is an explicit manual path. A positive shopping case with prose alone is excluded from usable results because the benchmark expects an actionable recommendation or owned alternative. HTTP success is reported separately.

**Grounding** means every returned reference belongs to the active wardrobe. **Hard constraints** cover completeness, distinct outfits, requested IDs or exclusions, occasion/style/season tags and availability for styling. For shopping they check category, currency and aggregate budget across proposed purchases. **Relevance proxies** check assigned details such as dressier shoes, a winter layer, a duplicate or navy follow-up. These are authored, automated heuristics. There was no independent style rating. **Classification** checks exact category, subcategory, color and pattern against the four reference fields.

The pre-run gates were ≥90% live usability, ≥90% hard-constraint adherence on applicable usable outputs, 100% grounding, ≥80% exact field accuracy, all six safe rejections and four recovery actions, live P95 ≤15 seconds including failures, and $0 incremental spend. Nearest-rank P95 is the longest paired observation at this sample size.

## Results

![Measured comparison of usable recommendations and median time for the same ten cases](../assets/evaluation-comparison.png)

| Paired metric | Gemini 3.5 Flash-Lite | Gemini 3.1 Flash-Lite | Local Rules / manual |
| --- | ---: | ---: | ---: |
| HTTP 200, all paired cases | 13/14 | 13/14 | 14/14 |
| Usable, all paired cases | 12/14 (85.7%) | 12/14 (85.7%) | 14/14, including 4 manual paths |
| Usable, recommendation cases | 8/10 | 8/10 | 10/10 |
| Grounding on usable recommendations | 8/8 | 8/8 | 10/10 |
| Hard constraints on scored usable outputs | 6/7 (85.7%) | 6/7 (85.7%) | 9/9 |
| Structured occasion adherence | 4/4 | 4/4 | 5/5 |
| Relevance proxies met on scored usable outputs | 6/6 | 5/6 | 3/7 |
| Classification fields correct / exact images | 16/16 · 4/4 | 16/16 · 4/4 | Manual, no prediction score |
| Mean / median / P95, all 14 paired requests | 2.02 / 1.92 / 3.71 s | 8.39 / 4.98 / 28.74 s | 3.9 / 3.0 / 7.9 ms |

Both Gemini lanes missed the usability and hard-constraint gates and met the observed grounding and classification gates. Gemini 3.1 missed the P95 gate. The comparison of relevance uses only usable responses, so the denominators differ. Neither model earns relevance credit for a rejected or empty result.

The local lane passed **6/6 safe input rejections**, **4/4 explicit recovery actions**, **7/7 manual-classification paths** and **4/4 expected empty states**. The two model lanes each reserved **15 provider attempts**, including one transient provider HTTP 503 with a same-model retry. Each returned 14 schema-valid payloads. The full set used **30 provider attempts and $0 in incremental provider charges**. Separately, **33 backend regression tests** passed, including controlled response rejection and a quota-failure recovery test. Those tests use stubs and are excluded from the live denominators.

[Per-case results (JSONL)](../evaluation/results.jsonl) · [Recomputed aggregates](../evaluation/summary.json) · [Run environment and provider attempts](../evaluation/run-metadata.json)

## Failure cases and product decisions

| Case | Observation | Product implication |
| --- | --- | --- |
| S04 · Two campus outfits | Both models returned schema-valid payloads and the application returned HTTP 502. The public benchmark does not preserve which business validation rejected the payload. Local Rules returned both. | Treat successful JSON parsing and a usable draft as separate events. Expose a one-outfit or explicit Local Rules retry when a multi-outfit request fails. |
| H02 · Existing white sneakers | Both models returned HTTP 200 with neither a recommendation nor a structured owned alternative. Local Rules suggested a purchase instead of surfacing the owned white sneakers. | Design an explicit “use what you own” result with a linked garment. An empty card list can obscure useful advice in text. |
| H04 · Navy coat follow-up | Both models proposed a navy skirt after a coat request with an €80 cap. The color check passed, but the category check failed. Local Rules returned a navy coat suggestion within budget. | Carry forward constraints in the UI and verify them again on the result. |
| S02 · Restaurant dinner | The 3.5 response paired a burgundy dress with loafers. The 3.1 response paired the dress with Chelsea boots, and Local Rules returned jeans and boots. All honored the explicit exclusions. | Compliance and occasion fit are separate. Use the dressier-footwear proxy for regression and validate preferences with participants. |
| H03 · A belt for work | Both models surfaced the existing black belt. Local Rules returned a wool cap that fit the broad accessory category and currency check. | Structured checks can miss the garment requested in text. Add subcategory relevance checks before treating shopping acceptance as a quality signal. |

For the pilot, keep Local Rules visible when the provider fails, and separate usability from appropriateness in the product dashboard. Multi-outfit requests need better reliability before they become the default. Use the seed wardrobe to reproduce the shopping continuity drift and then add more diverse wardrobes and true follow-up interactions to the next evaluation. The PRD should require both which constraint was retained and whether the resulting recommendation actually observes it. Keep classification editable and judge its usefulness by corrections during onboarding.

## Limits

These are one-run results from a single seeded wardrobe, an empty-state profile and a small set of synthetic photos. The English and Serbian prompts cover a narrow range of occasions. A structure check or a footwear proxy cannot determine cultural fit, comfort or whether a person wants to wear an outfit. No timing includes hosted cold starts, mobile work, concurrent traffic or the human effort to upload and label garments. The benchmark measures app requests, not model compute alone. Provider availability may differ on another day. The baseline fit-check scorer initially expected the live-only explanation field. That contract mismatch was corrected and the full local lane was rerun. Live scoring and the pre-run gates were unaffected. The test project had billing disabled, and app-side reservations count attempts including retries. The adapter does not persist provider token telemetry, so token consumption and paid-tier costs were not measured. [Gemini pricing](https://aistudio.google.com/docs/pricing) · [Gemini rate limits](https://aistudio.google.com/docs/rate-limits)

The [seven-day pilot](validation.md) is the proposed behavioral evaluation. Its wearing target is independent of the technical gates above.
