"""Validate fictional GRC risk-register records and summarize training scores."""
import argparse
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

FIELDS = ("risk_id", "asset", "description", "owner_role", "inherent_likelihood",
          "inherent_impact", "residual_likelihood", "residual_impact", "treatment",
          "status", "review_date", "evidence_reference", "fictional")
TREATMENTS = {"reduce", "avoid", "transfer", "accept"}
STATUSES = {"open", "in_progress", "review_pending", "closed"}
SCORE_FIELDS = FIELDS[4:8]


def score(likelihood, impact):
    """Return illustrative likelihood x impact, each an integer from 1 to 5."""
    if type(likelihood) is not int or type(impact) is not int:
        raise ValueError("scores must be integers")
    if not (1 <= likelihood <= 5 and 1 <= impact <= 5):
        raise ValueError("scores must be between 1 and 5")
    return likelihood * impact


def band(value):
    if type(value) is not int or not 1 <= value <= 25:
        raise ValueError("risk score outside 1-25")
    return "low" if value <= 4 else "moderate" if value <= 9 else "high" if value <= 16 else "critical"


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("unexpected CSV schema")
        rows = list(reader)
    if not rows:
        raise ValueError("no risk records")
    if any(None in r for r in rows):
        raise ValueError("extra CSV fields")
    return rows


def validate(rows):
    errors, seen = [], set()
    for line, row in enumerate(rows, 2):
        issues = []
        if any(not isinstance(row.get(key), str) or not row[key].strip() for key in FIELDS):
            errors.append(f"Row {line}: missing required field")
            continue
        risk_id = row["risk_id"].strip()
        if not re.fullmatch(r"R-[0-9]{3,}", risk_id):
            issues.append("invalid risk ID")
        if risk_id in seen:
            issues.append("duplicate risk ID")
        seen.add(risk_id)
        if row["fictional"].strip().lower() != "true":
            issues.append("fictional must be true")
        if row["status"].strip().lower() not in STATUSES:
            issues.append("invalid status")
        if row["treatment"].strip().lower() not in TREATMENTS:
            issues.append("invalid treatment")
        try:
            values = [int(row[f]) for f in SCORE_FIELDS]
            score(*values[:2])
            score(*values[2:])
        except ValueError:
            issues.append("likelihood and impact must be integers 1-5")
        try:
            if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", row["review_date"]):
                raise ValueError()
            date.fromisoformat(row["review_date"])
        except ValueError:
            issues.append("review date must be a valid YYYY-MM-DD date")
        if issues:
            errors.append(f"Row {line}: " + "; ".join(issues))
    return errors


def summarize(rows):
    result = []
    for row in rows:
        vals = [int(row[f]) for f in SCORE_FIELDS]
        before, after = score(*vals[:2]), score(*vals[2:])
        result.append({
            "risk_id": row["risk_id"].strip(), "owner_role": row["owner_role"].strip(),
            "inherent_score": before, "inherent_band": band(before),
            "residual_score": after, "residual_band": band(after),
            "residual_exceeds_inherent": after > before,
            "status": row["status"].strip().lower(),
        })
    result.sort(key=lambda r: (-r["residual_score"], r["risk_id"]))
    counts = Counter(r["residual_band"] for r in result)
    return {"total": len(result), "residual_bands": dict(sorted(counts.items())), "risks": result,
            "notice": "Fictional training data; scores do not demonstrate control effectiveness or conformity."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="CSV containing fictional training risks")
    args = parser.parse_args(argv)
    try:
        rows = load(args.csv_path)
        errors = validate(rows)
        if errors:
            print("\n".join(errors))
            return 1
        print(json.dumps(summarize(rows), indent=2))
        return 0
    except (ValueError, OSError, UnicodeError, csv.Error) as exc:
        print(f"Unable to process register: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
