import json
import os
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from weightlifting_log.core import DEMO, analyze, epley_1rm, volume_kg
from weightlifting_log.cli import grafico_svg
from weightlifting_log.server import Handler
from weightlifting_log.web import PAGINA_HTML

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_volume_and_epley(self):
        self.assertEqual(volume_kg(80, 3, 4), 960)
        self.assertAlmostEqual(epley_1rm(100, 3), 110.0)

    def test_demo(self):
        r = analyze(DEMO)
        self.assertEqual(len(r["rows"]), 3)
        self.assertEqual(r["cards"][0]["v"], "3900 kg")
        self.assertEqual(r["cards"][3]["v"], "hips through")
        self.assertEqual(r["warnings"], [])

    def test_warnings(self):
        r = analyze({"entries": [{"lift": "Snatch", "load_kg": 90, "reps": 1, "sets": 1,
                                   "angle_deg": 70, "target_deg": 45, "rpe": 9.8, "cues": []}]})
        self.assertIn("rpe_high", r["warnings"])
        self.assertIn("angle_dev", r["warnings"])

    def test_validation(self):
        with self.assertRaises(ValueError):
            analyze({"entries": []})
        with self.assertRaises(ValueError):
            analyze({"entries": [{"lift": "X", "load_kg": -1, "reps": 1, "sets": 1, "angle_deg": 45}]})

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class WebTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def test_health(self):
        with urllib.request.urlopen(self.base + "/api/health") as r:
            self.assertEqual(json.load(r), {"ok": True, "agente": "ara1778", "porta": 17780})

    def test_demo_endpoint(self):
        with urllib.request.urlopen(self.base + "/api/demo") as r:
            self.assertEqual(len(json.load(r)["rows"]), 3)

    def test_page_trilingual(self):
        for want in ['"en":', '"pt":', '"es":', "localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(want, PAGINA_HTML)
        for key in ["title", "slogan", "analyze", "load_demo", "results", "limits", "col0", "col3"]:
            self.assertGreaterEqual(PAGINA_HTML.count(f'"{key}":'), 3, key)

    def test_readmes_trilingual(self):
        links = {
            "README.md": ["README.pt-BR.md", "README.es.md", "assets/demo.gif"],
            "README.pt-BR.md": ["README.md", "README.es.md", "assets/demo.gif"],
            "README.es.md": ["README.md", "README.pt-BR.md", "assets/demo.gif"],
        }
        for f, want in links.items():
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in want:
                self.assertIn(link, txt, f + " " + link)


if __name__ == "__main__":
    unittest.main()
