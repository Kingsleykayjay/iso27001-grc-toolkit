import tempfile
import unittest
from pathlib import Path

from risk_review import band, load, score, summarize, validate

BASE = {
    "risk_id": "R-001", "asset": "example", "description": "fictional risk",
    "owner_role": "owner", "inherent_likelihood": "4", "inherent_impact": "5",
    "residual_likelihood": "2", "residual_impact": "3", "treatment": "reduce",
    "status": "open", "review_date": "2027-01-01",
    "evidence_reference": "DEMO", "fictional": "true",
}


class RiskTests(unittest.TestCase):
    def test_fixture(self):
        rows = load(Path(__file__).resolve().parents[1] / "examples/fictional_risks.csv")
        self.assertEqual(validate(rows), [])
        summary = summarize(rows)
        self.assertEqual(summary["total"], 4)
        self.assertEqual(summary["risks"][0]["risk_id"], "R-003")
        self.assertEqual(summary["risks"][0]["residual_score"], 20)

    def test_scoring(self):
        self.assertEqual(score(5, 5), 25)
        self.assertEqual(score(1, 1), 1)

    def test_bands(self):
        for n, expected in [(4, "low"), (5, "moderate"), (9, "moderate"),
                            (10, "high"), (16, "high"), (17, "critical")]:
            self.assertEqual(band(n), expected)

    def test_invalid_score(self):
        for n in (0, 6, 1.5, True):
            with self.assertRaises(ValueError):
                score(n, 1)

    def test_invalid_register_score(self):
        self.assertTrue(validate([dict(BASE, inherent_likelihood="6")]))

    def test_duplicate(self):
        self.assertTrue(validate([BASE, BASE.copy()]))

    def test_fictional_flag(self):
        self.assertTrue(validate([dict(BASE, fictional="false")]))

    def test_invalid_date(self):
        self.assertTrue(validate([dict(BASE, review_date="2027-02-30")]))

    def test_enums(self):
        self.assertTrue(validate([dict(BASE, treatment="unknown", status="approved")]))

    def test_missing_field(self):
        self.assertTrue(validate([dict(BASE, owner_role="")]))

    def test_residual_increase(self):
        result = summarize([dict(BASE, residual_likelihood="5", residual_impact="5")])
        self.assertTrue(result["risks"][0]["residual_exceeds_inherent"])

    def test_invalid_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.csv"
            p.write_text("wrong,header\na,b\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load(p)


if __name__ == "__main__":
    unittest.main()
