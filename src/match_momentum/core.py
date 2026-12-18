"""Core of ARA 1702 Match Momentum Tracker.

Events (chances, goals, saves, pressure...) carry a weight for their team.
Momentum at a minute is the decayed sum of past events: positive means the
home side is on top, negative means the away side is. From that wave we
derive swings (sign changes), turning points (events that flip or sharply
move the wave), dominant stretches and each side's share of the momentum.
"""
import html
import math
from collections import Counter

WEIGHTS = {"goal": 5.0, "big_chance": 3.0, "chance": 2.0,
           "save": 1.5, "shot": 1.0, "pressure": 0.5}
CHANCE_TYPES = {"big_chance", "chance", "shot"}
TAU = 12.0          # decay constant, minutes
SAMPLE_STEP = 5     # wave sampled every 5 minutes
STRETCH_MIN = 1.5   # |momentum| needed for a dominant stretch


def validate(match):
    if not isinstance(match, dict):
        raise ValueError("match must be an object")
    home, away = match.get("home"), match.get("away")
    if not home or not away:
        raise ValueError("match needs home and away team names")
    if home == away:
        raise ValueError("home and away must differ")
    events = match.get("events")
    if not events:
        raise ValueError("no events")
    for e in events:
        if e.get("team") not in ("home", "away"):
            raise ValueError(f"unknown team: {e.get('team')}")
        if e.get("type") not in WEIGHTS:
            raise ValueError(f"unknown event type: {e.get('type')}")
        minute = float(e["minute"])
        if not 0 <= minute <= 130:
            raise ValueError(f"minute out of range: {minute}")


def _signed(e):
    w = WEIGHTS[e["type"]]
    return w if e["team"] == "home" else -w


def momentum_at(events, minute, before=False):
    """Decayed momentum at `minute`. With before=True, events exactly at
    that minute are excluded (the wave just before they happen)."""
    total = 0.0
    for e in events:
        m = float(e["minute"])
        if m < minute or (m == minute and not before):
            total += _signed(e) * math.exp(-(minute - m) / TAU)
    return round(total, 3)


def analyze(match):
    validate(match)
    home, away = match["home"], match["away"]
    events = sorted(match["events"], key=lambda e: float(e["minute"]))
    last = max(90.0, max(float(e["minute"]) for e in events))
    minutes = list(range(0, int(last) + 1, SAMPLE_STEP))
    if minutes[-1] < last:
        minutes.append(int(last))
    series = [{"minute": m, "value": momentum_at(events, m)} for m in minutes]

    score = {"home": 0, "away": 0}
    chances = {"home": 0, "away": 0}
    by_type = {"home": Counter(), "away": Counter()}
    for e in events:
        by_type[e["team"]][e["type"]] += 1
        if e["type"] == "goal":
            score[e["team"]] += 1
        if e["type"] in CHANCE_TYPES:
            chances[e["team"]] += 1

    # Swings: the wave crosses zero between consecutive samples.
    swings = []
    for a, b in zip(series, series[1:]):
        if a["value"] == 0 or b["value"] == 0:
            continue
        if (a["value"] > 0) != (b["value"] > 0):
            swings.append({"minute": b["minute"],
                           "from": "home" if a["value"] > 0 else "away",
                           "to": "home" if b["value"] > 0 else "away"})

    # Turning points: an event that flips a wave already tilted at least
    # 1.0 to one side, or moves it by at least 3.0 in one blow (a goal or
    # a big chance landing).
    turning = []
    for e in events:
        m = float(e["minute"])
        before_v = momentum_at(events, m, before=True)
        after_v = momentum_at(events, m)
        flip = (abs(before_v) >= 1.0 and after_v != 0
                and (before_v > 0) != (after_v > 0))
        if flip or abs(after_v - before_v) >= 3.0:
            turning.append({"minute": e["minute"], "team": e["team"],
                            "type": e["type"], "note": e.get("note", ""),
                            "before": before_v, "after": after_v,
                            "flip": flip})

    # Dominant stretches: runs of samples with |value| >= STRETCH_MIN
    # on the same side, at least two samples long.
    stretches, run = [], []
    for s in series + [None]:
        side = None
        if s is not None and abs(s["value"]) >= STRETCH_MIN:
            side = "home" if s["value"] > 0 else "away"
        if run and (side is None or side != run[0][1]):
            if len(run) >= 2:
                peak = max(run, key=lambda r: abs(r[0]["value"]))[0]
                stretches.append({"team": run[0][1],
                                  "start": run[0][0]["minute"],
                                  "end": run[-1][0]["minute"],
                                  "peak_minute": peak["minute"],
                                  "peak": peak["value"]})
            run = []
        if side is not None:
            run.append((s, side))

    pos = sum(s["value"] for s in series if s["value"] > 0)
    neg = -sum(s["value"] for s in series if s["value"] < 0)
    share_home = round(100 * pos / (pos + neg), 1) if (pos + neg) else 50.0
    peak = max(series, key=lambda s: abs(s["value"]))
    biggest = max((abs(b["value"] - a["value"]), a["minute"], b["minute"])
                  for a, b in zip(series, series[1:]))

    return {
        "agent": "ara1702", "date": "2026-12-18",
        "home": home, "away": away, "score": score,
        "events": events, "series": series,
        "chances": chances,
        "by_type": {t: dict(sorted(c.items())) for t, c in by_type.items()},
        "swings": swings, "turning_points": turning,
        "stretches": stretches,
        "share_home_pct": share_home,
        "share_away_pct": round(100 - share_home, 1),
        "peak": {"minute": peak["minute"], "value": peak["value"],
                 "team": "home" if peak["value"] >= 0 else "away"},
        "biggest_swing": {"delta": round(biggest[0], 3),
                          "from_minute": biggest[1], "to_minute": biggest[2]},
        "final_momentum": series[-1]["value"],
    }


def demo_match():
    return {
        "home": "Amber FC", "away": "Harbor United",
        "events": [
            {"minute": 4, "team": "away", "type": "pressure", "note": "Harbor press high from kickoff"},
            {"minute": 9, "team": "away", "type": "chance", "note": "Header over the bar"},
            {"minute": 14, "team": "away", "type": "shot", "note": "Low drive, held"},
            {"minute": 18, "team": "home", "type": "chance", "note": "Counter down the right"},
            {"minute": 23, "team": "home", "type": "goal", "note": "Amber break the deadlock"},
            {"minute": 31, "team": "home", "type": "pressure", "note": "Amber pin Harbor back"},
            {"minute": 36, "team": "away", "type": "chance", "note": "Harbor grow back in"},
            {"minute": 41, "team": "away", "type": "goal", "note": "Equalizer before the break"},
            {"minute": 45, "team": "home", "type": "shot", "note": "Effort from distance"},
            {"minute": 52, "team": "away", "type": "big_chance", "note": "One on one, dragged wide"},
            {"minute": 58, "team": "home", "type": "big_chance", "note": "Off the post"},
            {"minute": 63, "team": "away", "type": "save", "note": "Harbor keeper denies Amber"},
            {"minute": 68, "team": "home", "type": "chance", "note": "Cutback blocked"},
            {"minute": 74, "team": "home", "type": "goal", "note": "Amber retake the lead"},
            {"minute": 79, "team": "away", "type": "chance", "note": "Harbor chase the game"},
            {"minute": 85, "team": "away", "type": "big_chance", "note": "Late header, inches wide"},
            {"minute": 88, "team": "home", "type": "save", "note": "Amber keeper saves the points"},
            {"minute": 90, "team": "home", "type": "pressure", "note": "Amber see it out"},
        ],
    }


def chart_svg(match):
    s = analyze(match)
    series = s["series"]
    last = series[-1]["minute"] or 90
    vmax = max(4.0, max(abs(p["value"]) for p in series))
    x0, x1, zero, amp = 70, 830, 250, 160

    def X(m):
        return x0 + m / last * (x1 - x0)

    def Y(v):
        return zero - v / vmax * amp

    home, away = html.escape(s["home"]), html.escape(s["away"])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 500" role="img" aria-label="Match momentum wave chart">',
           '<rect width="880" height="500" fill="#171006"/>',
           f'<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#fff7e0">ARA 1702 — Momentum wave: {home} {s["score"]["home"]}–{s["score"]["away"]} {away}</text>',
           f'<text x="{x0}" y="86" font-family="monospace" font-size="15" fill="#fbbf24">{home} on top</text>',
           f'<text x="{x0}" y="446" font-family="monospace" font-size="15" fill="#38bdf8">{away} on top</text>']
    bar_w = (x1 - x0) / max(len(series), 1) * 0.62
    for p in series:
        y = Y(p["value"])
        color = "#fbbf24" if p["value"] >= 0 else "#38bdf8"
        out.append(f'<rect x="{X(p["minute"]) - bar_w / 2:.1f}" y="{min(y, zero):.1f}" '
                   f'width="{bar_w:.1f}" height="{abs(zero - y):.1f}" rx="3" fill="{color}" opacity="0.55"/>')
    line = " ".join(f"{X(p['minute']):.1f},{Y(p['value']):.1f}" for p in series)
    out.append(f'<line x1="{x0}" y1="{zero}" x2="{x1}" y2="{zero}" stroke="#fef3c7" stroke-width="1.5" opacity="0.6"/>')
    out.append(f'<polyline points="{line}" fill="none" stroke="#fff7e0" stroke-width="4" stroke-linejoin="round"/>')
    for e in s["events"]:
        if e["type"] != "goal":
            continue
        m = float(e["minute"])
        v = momentum_at(s["events"], m)
        color = "#fbbf24" if e["team"] == "home" else "#38bdf8"
        out.append(f'<circle cx="{X(m):.1f}" cy="{Y(v):.1f}" r="9" fill="{color}" stroke="#ffffff" stroke-width="2.5"/>')
        label_y = Y(v) - 18 if e["team"] == "home" else Y(v) + 30
        out.append(f'<text x="{X(m) - 26:.1f}" y="{label_y:.1f}" font-family="monospace" font-size="14" font-weight="700" fill="{color}">GOAL {e["minute"]}\'</text>')
    for m in range(0, int(last) + 1, 15):
        out.append(f'<text x="{X(m) - 12:.1f}" y="478" font-family="monospace" font-size="13" fill="#d6c48f">{m}\'</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
