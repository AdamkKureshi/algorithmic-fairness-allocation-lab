"""Continuous hours. Keep full precision until presentation."""
from dataclasses import dataclass
from itertools import groupby
from math import fsum

from .model import District, check

RULES = ("equal", "population", "need", "deprivation", "benefit")


@dataclass(frozen=True)
class Result:
    hours: dict[str, float]
    unused: float


def _distribute(rows, target, weight):
    """Fix capped awards, then recompute shares using original weights."""
    active = {d: weight(d) for d in rows if d.cap > 0}
    fixed = {}
    while active:
        remaining = max(0, target - fsum(fixed.values()))
        total = fsum(active.values())
        shares = {d: remaining * (w / total) for d, w in active.items()}
        saturated = [d for d, x in shares.items() if x >= d.cap]
        if not saturated:
            fixed.update(shares)
            break
        for d in saturated:
            fixed[d] = d.cap
            del active[d]
    return fixed


def allocate(rows, budget, rule, alpha=1.0):
    check("budget", budget)
    check("alpha", alpha, 1)
    rows = tuple(rows)
    if not rows or any(not isinstance(d, District) for d in rows):
        raise ValueError("Expected at least one District")
    if len({d.district_id for d in rows}) != len(rows):
        raise ValueError("Duplicate district ID")
    if rule not in RULES:
        raise ValueError(f"Unknown rule: {rule}")
    target = min(budget, fsum(d.cap for d in rows))
    weights = {
        "equal": lambda d: 1,
        "population": lambda d: d.population,
        "need": lambda d: d.unmet,
        "deprivation": lambda d: d.unmet * (1 + alpha * d.deprivation_index),
    }
    if rule == "benefit":
        awards = {}
        def benefit(d):
            return d.benefit_per_hour

        for _, tied in groupby(sorted(rows, key=benefit, reverse=True), benefit):
            left = target - fsum(awards.values())
            if left <= 0:
                break
            awards.update(_distribute(tied, left, weights["equal"]))
    else:
        awards = _distribute(rows, target, weights[rule])
    return Result({d.district_id: awards.get(d, 0.0) for d in rows}, budget - target)
