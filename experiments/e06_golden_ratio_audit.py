"""E06 v0.1 descriptive golden-ratio distance audit.

This script deliberately performs no inferential test: the two candidate
values are post-selected and belong to one dependent Resonance Chain effect.
"""
from pathlib import Path
import csv
import math

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results" / "e06_v01_candidate_ledger.csv"
OUTPUT = ROOT / "results" / "e06_v01_phi_distance.csv"

PHI = (1 + math.sqrt(5)) / 2
INV_PHI = 1 / PHI

rows = []
with SOURCE.open(newline="", encoding="utf-8") as handle:
    for item in csv.DictReader(handle):
        value = float(item["value"])
        if item["unit"] == "percent":
            observed_ratio = value / 100
            reference = INV_PHI
            scale = 1
            absolute_error = abs(observed_ratio - reference)
            error_unit = "ratio"
        elif item["unit"] == "damage_points":
            observed_ratio = value / 100000
            reference = INV_PHI
            scale = 100000
            absolute_error = abs(value - scale * reference)
            error_unit = "damage_points_vs_100000_over_phi"
        else:
            continue
        rows.append({
            "parameter_id": item["parameter_id"],
            "dependency_group": item["dependency_group"],
            "observed_value": value,
            "unit": item["unit"],
            "candidate_reference": "1/phi",
            "phi": f"{PHI:.15f}",
            "inverse_phi": f"{INV_PHI:.15f}",
            "absolute_error": f"{absolute_error:.12g}",
            "error_unit": error_unit,
            "inferential_status": "descriptive_only_not_independent",
        })

with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Descriptive comparisons written: {len(rows)}")
print("No p-value computed: post-selected dependent observations.")
