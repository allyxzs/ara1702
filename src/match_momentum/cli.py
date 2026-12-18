import argparse
import json
import sys

from .core import analyze, chart_svg, demo_match
from .server import serve

TEXT = {
    "en": {"title": "ARA 1702 — Match Momentum Tracker (demo, 2026-12-18)",
           "chances": "chances", "share": "momentum share",
           "swings": "swings", "turning": "turning points",
           "peak": "peak", "final": "final momentum", "at": "at"},
    "pt": {"title": "ARA 1702 — Rastreador de Momentum da Partida (demo, 2026-12-18)",
           "chances": "chances", "share": "fatia do momentum",
           "swings": "oscilações", "turning": "pontos de virada",
           "peak": "pico", "final": "momentum final", "at": "aos"},
    "es": {"title": "ARA 1702 — Rastreador de Momento del Partido (demo, 2026-12-18)",
           "chances": "ocasiones", "share": "cuota de momento",
           "swings": "oscilaciones", "turning": "puntos de inflexión",
           "peak": "pico", "final": "momento final", "at": "al"},
}


def show(s, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    print(f"{s['home']} {s['score']['home']}–{s['score']['away']} {s['away']}")
    for e in s["events"]:
        name = s["home"] if e["team"] == "home" else s["away"]
        print(f"- {e['minute']:>3}' {name:<15} {e['type']:<11} {e.get('note', '')}")
    print(f"{t['chances']}: {s['home']} {s['chances']['home']} · "
          f"{s['away']} {s['chances']['away']} | "
          f"{t['share']}: {s['share_home_pct']}%–{s['share_away_pct']}% | "
          f"{t['swings']}: {len(s['swings'])} | "
          f"{t['turning']}: {len(s['turning_points'])} | "
          f"{t['peak']} {s['peak']['value']:+.2f} {t['at']} {s['peak']['minute']}' | "
          f"{t['final']} {s['final_momentum']:+.2f}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1702 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1702")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "track", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_match()), a.lang)
        return 0
    if a.cmd == "track":
        if not a.arg:
            print("usage: ara1702 track exemplo/partida.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_match()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
