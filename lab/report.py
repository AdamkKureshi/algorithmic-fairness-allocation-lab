"""Reproduce the Stage 3 comparisons with python -m lab.report."""
from pathlib import Path
from .demo import write_csv
from .metrics import evaluate
from .scenarios import A, D, generate


def reports():
    summaries, details = [], []
    generated = tuple(d for d, _ in generate())
    for case, rows, budget in (("A", A, 60), ("D", D, 120), ("Synthetic", generated, 6000)):
        summary, detail = evaluate(rows, budget)
        summaries.extend(dict(case=case, **r) for r in summary)
        details.extend(dict(case=case, **r) for r in detail)
    return {"strategy_metrics.csv": summaries, "district_metrics.csv": details}


def main():
    folder = Path(__file__).resolve().parents[1] / "data"
    folder.mkdir(exist_ok=True)
    tables = reports()
    for name, records in tables.items():
        write_csv(folder / name, records)
    print("Case      Rule           Minimum   Gap(pp)   Gini      Benefit    Loss")
    for r in tables["strategy_metrics.csv"]:
        print(f"{r['case']:9} {r['rule']:12} {r['minimum_coverage']:9.2%} "
              f"{r['coverage_gap_pp']:9.2f} {r['coverage_gini']:7.4f} "
              f"{r['benefit_units']:12.2f} {r['relative_efficiency_loss']:8.2%}")


if __name__ == "__main__":
    main()
