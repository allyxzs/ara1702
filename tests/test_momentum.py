import json
import math
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from match_momentum.core import analyze, chart_svg, demo_match, momentum_at
from match_momentum.server import health
from match_momentum.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestMomentum(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_match())
        self.assertEqual(s["score"], {"home": 2, "away": 1})
        self.assertEqual(s["chances"], {"home": 4, "away": 6})
        self.assertEqual(s["share_home_pct"], 53.8)
        self.assertEqual(s["share_away_pct"], 46.2)
        self.assertEqual(len(s["swings"]), 7)
        self.assertEqual([t["minute"] for t in s["turning_points"]],
                         [18, 23, 41, 52, 58, 74, 85])
        self.assertEqual(len(s["stretches"]), 4)
        self.assertEqual(s["peak"]["minute"], 75)
        self.assertAlmostEqual(s["peak"]["value"], 5.241, places=3)
        self.assertAlmostEqual(s["final_momentum"], 0.494, places=3)
        self.assertEqual(s["series"][0], {"minute": 0, "value": 0.0})
        self.assertEqual(s["date"], "2026-12-18")

    def test_momentum_decay(self):
        ev = [{"minute": 10, "team": "home", "type": "goal"}]
        self.assertEqual(momentum_at(ev, 10), 5.0)
        self.assertEqual(momentum_at(ev, 10, before=True), 0.0)
        self.assertAlmostEqual(momentum_at(ev, 22), round(5 / math.e, 3), places=3)
        away = [{"minute": 10, "team": "away", "type": "big_chance"}]
        self.assertEqual(momentum_at(away, 10), -3.0)
        self.assertEqual(momentum_at(ev, 5), 0.0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze({"home": "A", "away": "B", "events": []})
        with self.assertRaises(ValueError):
            analyze({"home": "A", "away": "A",
                     "events": [{"minute": 1, "team": "home", "type": "goal"}]})
        bad = demo_match()
        bad["events"] = [dict(bad["events"][0], type="red_card")]
        with self.assertRaises(ValueError):
            analyze(bad)
        bad2 = demo_match()
        bad2["events"] = [dict(bad2["events"][0], minute=200)]
        with self.assertRaises(ValueError):
            analyze(bad2)
        bad3 = demo_match()
        bad3["events"] = [dict(bad3["events"][0], team="referee")]
        with self.assertRaises(ValueError):
            analyze(bad3)

    def test_chart_deterministic(self):
        svg = chart_svg(demo_match())
        self.assertEqual(svg, chart_svg(demo_match()))
        self.assertIn("Amber FC 2–1 Harbor United", svg)
        self.assertEqual(svg.count("GOAL"), 3)
        self.assertIn("#fbbf24", svg)

    def test_health(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1702", "porta": 17020})

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1702-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       '||"en"']:
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r"(?<![A-Za-z_])([a-z_]+):\"", m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreaterEqual(len(blocks["en"]), 25)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "17020"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/partida.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh))
        self.assertEqual(s["score"], {"home": 2, "away": 1})
        self.assertEqual(len(s["events"]), 18)


if __name__ == "__main__":
    unittest.main()
