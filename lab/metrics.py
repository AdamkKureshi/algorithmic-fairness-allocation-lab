"""District and strategy indicators for the five baseline policies."""
from math import fsum
from .allocation import RULES, allocate
from .model import check


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def coverage_gini(values):
    """Unweighted population Gini using ordered ranks, without sample correction."""
    ordered = list(values)
    for c in ordered:
        check("coverage", c, 1)
    ordered.sort()
    n = len(ordered)
    gaps = fsum((2*i - n - 1)*c for i, c in enumerate(ordered, 1))
    return ratio(max(0, gaps), n * fsum(ordered))


def _district(d, x):
    need = d.required_hours
    return dict(
        district_id=d.district_id, allocated_hours=x,
        hours_per_1000=1000*x/d.population,
        existing_coverage=ratio(min(need, d.existing_hours), need),
        final_coverage=ratio(min(need, d.existing_hours+x), need),
        unmet_fraction_addressed=ratio(x, d.unmet),
        remaining_hours=d.unmet-x,
        capacity_blocked_hours=d.unmet-d.cap,
        deliverable_unfunded_hours=d.cap-x,
        benefit_units=x*d.benefit_per_hour,
    )


def evaluate(rows, budget, alpha=1.0):
    """Use the same inputs and optimal benefit benchmark for every policy."""
    rows = tuple(rows)
    results = {rule: allocate(rows, budget, rule, alpha) for rule in RULES}
    best = fsum(results["benefit"].hours[d.district_id]*d.benefit_per_hour for d in rows)
    summaries, details = [], []
    for rule, result in results.items():
        meta = dict(rule=rule, budget=budget, alpha=alpha if rule=="deprivation" else None)
        districts = [_district(d, result.hours[d.district_id]) for d in rows]
        details.extend({**meta, **r} for r in districts)
        coverage = [r["final_coverage"] for r in districts if r["final_coverage"] is not None]
        totals = {k: fsum(r[k] for r in districts) for k in (
            "allocated_hours", "remaining_hours", "capacity_blocked_hours",
            "deliverable_unfunded_hours", "benefit_units")}
        summaries.append(dict(
            **meta, **totals, eligible_districts=len(coverage),
            minimum_coverage=min(coverage, default=None),
            coverage_gap_pp=100*(max(coverage)-min(coverage)) if coverage else None,
            coverage_gini=coverage_gini(coverage),
            unused_hours=result.unused,
            budget_utilisation=ratio(totals["allocated_hours"], budget),
            optimal_benefit=best,
            relative_efficiency_loss=ratio(max(0, best-totals["benefit_units"]), best),
        ))
    return summaries, details
