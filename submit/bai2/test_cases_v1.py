import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from calc_total_v1 import solve

SCRIPT = str(Path(__file__).resolve().with_name("calc_total_v1.py"))


def order(subtotal: object, shipping: object = 30000):
    return solve({"id": "a", "subtotal": subtotal, "shipping": shipping})


class TestRules(unittest.TestCase):
    def test_boundaries(self):
        # subtotal, discount, shipping, total
        cases = [
            (0, 0, 30000, 30000),
            (520000, 0, 30000, 550000),
            (520001, 46800, 30000, 503201),
            (1055555, 94999, 30000, 990556),
            (1055556, 95000, 30000, 990556),
            (1079999, 95000, 30000, 1014999),
            (1080000, 95000, 0, 985000),
            (1000000000, 95000, 0, 999905000),
        ]
        for sub, disc, ship, total in cases:
            with self.subTest(subtotal=sub):
                self.assertEqual(order(sub), {
                    "id": "a", "automatic_discount": disc, "voucher_discount": 0,
                    "shipping": ship, "total": total})

    def test_max_shipping(self):
        self.assertEqual(order(0, 1000000000)["total"], 1000000000)

    def test_invalid(self):
        bad = {"id": "a", "error": "INVALID_INPUT"}
        for v in (True, False, "1", None, 1.5, 1.0, -1, 1000000001):
            with self.subTest(value=v):
                self.assertEqual(order(v), bad)
                self.assertEqual(order(1, v), bad)
        self.assertEqual(solve({"id": "a", "subtotal": 1}), bad)
        self.assertEqual(solve({"id": "a", "shipping": 1}), bad)

    def test_extra_fields_ignored(self):
        r = solve({"id": "a", "subtotal": 100, "shipping": 0,
                "voucher": "X", "voucher_discount": 50})
        self.assertEqual((r["voucher_discount"], r["total"]), (0, 100))


class TestCli(unittest.TestCase):
    def test_stdin_and_file_keep_processing(self):
        data = ('[{"id":"x","subtotal":"1","shipping":0},'
                '{"id":"big","subtotal":' + "9" * 5000 + ',"shipping":0},'
                '{"id":"y","subtotal":600000,"shipping":20000}]')
        # Chạy trong thư mục tạm để không ghi đè output_v1.json
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "in.json"
            path.write_text(data, encoding="utf-8")
            for args, stdin in (([], data), ([str(path)], None)):
                p = subprocess.run([sys.executable, SCRIPT, *args], input=stdin,
                                capture_output=True, text=True, check=True,
                                cwd=tmp)
                out = json.loads(p.stdout)
                self.assertEqual([r["id"] for r in out], ["x", "big", "y"])
                self.assertEqual(out[0]["error"], "INVALID_INPUT")
                self.assertEqual(out[1]["error"], "INVALID_INPUT")
                self.assertEqual(out[2]["total"], 566000)


if __name__ == "__main__":
    unittest.main()
