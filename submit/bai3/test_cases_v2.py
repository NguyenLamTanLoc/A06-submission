import importlib.util
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from calc_total_v2 import solve

SCRIPT = str(Path(__file__).resolve().with_name("calc_total_v2.py"))


def load_v1():
    # Nạp bản v1 từ thư mục bai2 nằm cạnh bai3
    path = Path(__file__).resolve().parents[1] / "bai2" / "calc_total_v1.py"
    spec = importlib.util.spec_from_file_location("calc_total_v1", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.solve


solve_v1 = load_v1()


def order(subtotal: object, eligible: object, shipping: object = 30000):
    return solve({"id": "a", "subtotal": subtotal, "eligible": eligible,
                "shipping": shipping})


class TestRules(unittest.TestCase):
    def test_boundaries(self):
        # subtotal, eligible, discount, shipping, total
        cases = [
            (900000, 0, 0, 30000, 930000),
            (900000, 520000, 0, 30000, 930000),
            (900000, 520001, 46800, 30000, 883200),
            (2000000, 1055555, 94999, 0, 1905001),
            (2000000, 1055556, 95000, 0, 1905000),
            (1079999, 600000, 54000, 30000, 1055999),
            (1080000, 0, 0, 0, 1080000),
            (1000000000, 1000000000, 95000, 0, 999905000),
        ]
        for sub, eli, disc, ship, total in cases:
            with self.subTest(subtotal=sub, eligible=eli):
                self.assertEqual(order(sub, eli), {
                    "id": "a", "automatic_discount": disc, "voucher_discount": 0,
                    "shipping": ship, "total": total})

    def test_max_shipping(self):
        self.assertEqual(order(0, 0, 1000000000)["total"], 1000000000)

    def test_invalid(self):
        bad = {"id": "a", "error": "INVALID_INPUT"}
        for v in (True, False, "1", None, 1.5, 1.0, -1, 1000000001):
            with self.subTest(value=v):
                self.assertEqual(order(v, 0), bad)
                self.assertEqual(order(1, v), bad)
                self.assertEqual(order(1, 0, v), bad)
        self.assertEqual(order(100, 101), bad)
        self.assertEqual(solve({"id": "a", "subtotal": 1, "eligible": 1}), bad)
        self.assertEqual(solve({"id": "a", "shipping": 1, "eligible": 0}), bad)
        self.assertEqual(solve({"id": "a", "subtotal": 1, "shipping": 1}), bad)

    def test_extra_fields_ignored(self):
        r = solve({"id": "a", "subtotal": 100, "eligible": 100, "shipping": 0,
                "voucher": "X", "voucher_discount": 50})
        self.assertEqual((r["voucher_discount"], r["total"]), (0, 100))


class TestSameAsV1(unittest.TestCase):
    def test_eligible_equals_subtotal(self):
        rng = random.Random(0)
        values = [0, 1, 520000, 520001, 1055555, 1055556, 1079999, 1080000,
                1000000000]
        values += [rng.randint(0, 2_000_000) for _ in range(10000)]
        for sub in values:
            old = {"id": "a", "subtotal": sub, "shipping": 30000}
            self.assertEqual(solve({**old, "eligible": sub}), solve_v1(old), sub)


class TestCli(unittest.TestCase):
    def test_stdin_and_file_keep_processing(self):
        data = ('[{"id":"x","subtotal":10,"eligible":11,"shipping":0},'
                '{"id":"big","subtotal":10,"eligible":' + "9" * 5000 +
                ',"shipping":0},'
                '{"id":"y","subtotal":900000,"eligible":600000,"shipping":20000}]')
        # Chạy trong thư mục tạm để không ghi đè output.json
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
                self.assertEqual(out[2]["total"], 866000)


if __name__ == "__main__":
    unittest.main()
