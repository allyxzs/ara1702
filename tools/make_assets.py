#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real UI: scoreboard strip, momentum wave with amber bars above
the line (home) and sky bars below it (away), event markers, KPI cards.
Data comes from the agent's own deterministic demo.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from match_momentum.core import analyze, demo_match  # noqa: E402

AMBER = (251, 191, 36)
SKY = (56, 189, 248)
DATA = analyze(demo_match())


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = "/usr/share/fonts/truetype/dejavu/" + name
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def frame(t=1.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (20, 13, 3))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(20 + int(14 * y / H), 13 + int(8 * y / H), 3 + int(10 * y / H)))
    d.ellipse([-200, -240, 420, 300], fill=AMBER + (34,))
    d.ellipse([840, 460, 1380, 940], fill=SKY + (28,))
    # top bar pills
    d.rounded_rectangle([48, 32, 620, 88], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 46), "ARA 1702 · Match Momentum Tracker", font=font(25, True), fill=(255, 247, 224))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 32, x + 60, 88], 28, fill=AMBER if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 48), lab, font=font(20, True), fill=(69, 26, 3) if i == 0 else (253, 230, 138))
    # scoreboard strip
    d.rounded_rectangle([48, 112, 1152, 252], 30, fill=(255, 255, 255, 16), outline=(255, 255, 255, 50), width=2)
    d.text((84, 132), "HOME", font=font(18, True), fill=AMBER)
    d.text((84, 158), DATA["home"], font=font(36, True), fill=(255, 255, 255))
    d.text((84, 206), f"{DATA['chances']['home']} chances", font=font(20), fill=(231, 211, 161))
    score = f"{DATA['score']['home']}–{DATA['score']['away']}"
    d.text((600 - d.textlength(score, font=font(84, True)) / 2, 128), score, font=font(84, True), fill=(255, 247, 224))
    away = DATA["away"]
    d.text((1116 - d.textlength("AWAY", font=font(18, True)), 132), "AWAY", font=font(18, True), fill=SKY)
    d.text((1116 - d.textlength(away, font=font(36, True)), 158), away, font=font(36, True), fill=(255, 255, 255))
    ch = f"{DATA['chances']['away']} chances"
    d.text((1116 - d.textlength(ch, font=font(20)), 206), ch, font=font(20), fill=(231, 211, 161))
    # momentum share bar
    share_w = int(1032 * DATA["share_home_pct"] / 100)
    d.rounded_rectangle([84, 231, 84 + share_w, 244], 7, fill=AMBER)
    d.rounded_rectangle([84 + share_w, 231, 1116, 244], 7, fill=SKY)
    # wave panel
    d.rounded_rectangle([48, 276, 860, 702], 30, fill=(255, 255, 255, 16), outline=(255, 255, 255, 50), width=2)
    d.text((80, 296), "Momentum wave", font=font(28, True), fill=(255, 247, 224))
    series = DATA["series"]
    last = series[-1]["minute"] or 90
    vmax = max(4.0, max(abs(p["value"]) for p in series))
    x0, x1, zero, amp = 96, 816, 500, 138

    def X(m):
        return x0 + m / last * (x1 - x0)

    def Y(v):
        return zero - v / vmax * amp

    shown = 2 + int((len(series) - 2) * t)
    bw = (x1 - x0) / len(series) * 0.6
    for p in series[:shown]:
        y = Y(p["value"])
        col = AMBER if p["value"] >= 0 else SKY
        d.rounded_rectangle([X(p["minute"]) - bw / 2, min(y, zero), X(p["minute"]) + bw / 2, max(y, zero)],
                            4, fill=col + (150,))
    d.line([(x0, zero), (x1, zero)], fill=(254, 243, 199, 160), width=2)
    pts = [(X(p["minute"]), Y(p["value"])) for p in series[:shown]]
    if len(pts) > 1:
        d.line(pts, fill=(255, 247, 224), width=5, joint="curve")
    horizon = series[shown - 1]["minute"]
    for e in DATA["events"]:
        if e["minute"] > horizon:
            continue
        v = min(series, key=lambda p: abs(p["minute"] - e["minute"]))["value"]
        x, y = X(e["minute"]), Y(v)
        col = AMBER if e["team"] == "home" else SKY
        r = 13 if e["type"] == "goal" else 8
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255), width=3)
    for m in range(0, int(last) + 1, 15):
        d.text((X(m) - 14, 662), f"{m}'", font=font(19), fill=(214, 196, 143))
    # KPI cards
    cards = [("SWINGS", str(len(DATA["swings"]))),
             ("TURNING POINTS", str(len(DATA["turning_points"]))),
             ("PEAK", f"+{DATA['peak']['value']:.2f} · {DATA['peak']['minute']}'")]
    for i, (lab, val) in enumerate(cards):
        y = 276 + i * 146
        d.rounded_rectangle([884, y, 1152, y + 126], 26, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
        d.text((912, y + 18), lab, font=font(18, True), fill=AMBER)
        d.text((912, y + 52), val, font=font(36, True), fill=(255, 255, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame((i + 1) / 14) for i in range(14)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=150, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
