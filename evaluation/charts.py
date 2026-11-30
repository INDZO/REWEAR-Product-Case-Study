#!/usr/bin/env python3
"""Render the case-study charts from the RICE CSV and measured summary."""

import csv
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SCALE = 2
IVORY = "#f7f5ee"
INK = "#232c24"
GREEN = "#355441"
PALE = "#819480"
LINE = "#dedfd5"
MUTED = "#505d52"


def font(face, points):
    system = Path("/System/Library/Fonts/Supplemental") / face
    try:
        return ImageFont.truetype(str(system if system.exists() else face), points * SCALE)
    except OSError:
        fallback = "DejaVuSerif.ttf" if "Georgia" in face else "DejaVuSans.ttf"
        return ImageFont.truetype(fallback, points * SCALE)


class Canvas:
    def __init__(self, width, height):
        self.image = Image.new("RGB", (width * SCALE, height * SCALE), IVORY)
        self.pen = ImageDraw.Draw(self.image)

    def text(self, x, y, value, *, size=17, fill=INK, serif=False, bold=False):
        face = ("Georgia.ttf" if serif else "Arial Bold.ttf" if bold else "Arial.ttf")
        self.pen.text((x * SCALE, y * SCALE), value, font=font(face, size), fill=fill)

    def box(self, x0, y0, x1, y1, color):
        self.pen.rectangle(tuple(v * SCALE for v in (x0, y0, x1, y1)), fill=color)

    def heading(self, title, subtitle):
        self.text(38, 28, title, size=34, serif=True)
        self.text(40, 79, subtitle, size=17, fill=MUTED)

    def save(self, filename):
        self.image.save(ROOT / "assets" / filename, optimize=True)


def rice_chart():
    with (ROOT / "prioritization" / "rice-analysis.csv").open() as source:
        data = list(csv.DictReader(source))
    chart = Canvas(1030, 500)
    chart.heading("What mattered most for the pilot",
                  "RICE scores for seven capabilities · four-week planning scenario")
    origin, width = 390, 550
    for tick in (0, 4, 8, 12, 16):
        x = origin + width * tick // 16
        chart.box(x, 132, x + 0.5, 441, LINE)
        chart.text(x - 4, 451, str(tick), size=13, fill=MUTED)
    for index, row in enumerate(data):
        y = 142 + 43 * index
        score = float(row["rice"])
        end = origin + width * score / 16
        chart.text(40, y, row["feature"])
        chart.box(origin, y + 1, end, y + 21, GREEN if index < 2 else PALE)
        chart.text(end + 10, y + 1, f"{score:.2f}", size=16, bold=index < 2)
    chart.save("rice-ranking.png")


def evaluation_chart():
    summary = json.loads((ROOT / "evaluation" / "summary.json").read_text())
    chart = Canvas(1030, 442)
    chart.heading("What the app returned",
                  "The same 10 recommendation scenarios per mode · classification excluded")
    chart.text(246, 138, "Usable recommendations", size=17, bold=True)
    chart.text(626, 138, "Median request time", size=17, bold=True)
    modes = [
        ("gemini-3.5-flash-lite", "Gemini 3.5 Flash-Lite"),
        ("gemini-3.1-flash-lite", "Gemini 3.1 Flash-Lite"),
        ("local", "Local Rules"),
    ]
    times = [summary[mode]["recommendation_latency_ms_paired"]["median"] / 1000 for mode, _ in modes]
    max_time = max(times) * 1.12
    for index, ((mode, label), seconds) in enumerate(zip(modes, times)):
        stat = summary[mode]
        usable, total = stat["usable_recommendations_paired"]
        y = 187 + index * 63
        chart.text(40, y, label, bold=index == 0)
        chart.box(246, y + 3, 504, y + 25, LINE)
        chart.box(246, y + 3, 246 + 258 * usable / total, y + 25, GREEN)
        chart.text(516, y + 3, f"{usable}/{total}", size=15)
        chart.box(626, y + 3, 626 + max(2, 292 * seconds / max_time), y + 25, PALE)
        chart.text(937, y + 3, f"{seconds:.3f} s" if seconds < .1 else f"{seconds:.2f} s", size=15)
    chart.text(40, 389, "Usable means a successful response with a recommendation or owned alternative.", size=14, fill=MUTED)
    chart.text(40, 410, "Latency includes failed requests, excludes cutouts and setup, and is measured locally.", size=14, fill=MUTED)
    chart.save("evaluation-comparison.png")


if __name__ == "__main__":
    rice_chart()
    evaluation_chart()
