"""Run with python -m lab.demo. Writes only the two named synthetic CSVs."""
import csv
from pathlib import Path
from math import fsum

from .allocation import RULES, allocate
from .scenarios import A, D, generate


def write_csv(path, records):
    with path.open("w", encoding="utf8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def comparison(rows, budget):
    records = []
    for rule in RULES:
        result = allocate(rows, budget, rule)
        records.append(dict(rule=rule, budget=budget, alpha=1 if rule == "deprivation" else "",
                            **result.hours, unused=result.unused))
    return records


def main():
    folder = Path(__file__).resolve().parents[1] / "data"
    folder.mkdir(exist_ok=True)
    districts, records = zip(*generate())
    write_csv(folder / "synthetic_districts.csv", records)
    write_csv(folder / "allocations.csv", comparison(districts, 6000))
    for name, rows, budget in [("A", A, 60), ("D", D, 120), ("Synthetic", districts, 6000)]:
        print(name, " | ".join(d.district_id for d in rows), "| benefit | unused")
        for record in comparison(rows, budget):
            benefit = fsum(record[d.district_id] * d.benefit_per_hour for d in rows)
            print(f"{record['rule']:12}", *(f"{record[d.district_id]:7.2f}" for d in rows),
                  f"| {benefit:.2f} | {record['unused']:.2f}")


if __name__ == "__main__":
    main()
