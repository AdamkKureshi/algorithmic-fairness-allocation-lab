from dataclasses import replace
from math import nan
from pathlib import Path

import pytest

from lab.demo import write_csv
from lab.metrics import coverage_gini, evaluate
from lab.report import reports
from lab.scenarios import A, D, generate


def test_case_a():
    summaries, details = evaluate(A, 60)
    r = summaries[3]
    assert r["rule"] == "deprivation"
    assert r["minimum_coverage"] == pytest.approx(.4)
    assert r["coverage_gap_pp"] == pytest.approx(20)
    assert r["coverage_gini"] == pytest.approx(.4 / 4.56)
    assert r["relative_efficiency_loss"] == pytest.approx(78/180)
    assert r["remaining_hours"] == 150
    assert r["capacity_blocked_hours"] == 20
    assert r["deliverable_unfunded_hours"] == 130
    a = next(x for x in details if x["rule"] == "deprivation" and x["district_id"] == "A")
    assert a["hours_per_1000"] == 6
    assert a["existing_coverage"] == .5
    assert a["final_coverage"] == .6
    assert a["unmet_fraction_addressed"] == .2
    assert a["remaining_hours"] == 24
    assert a["benefit_units"] == 12


def test_case_d():
    s, _ = evaluate(D, 120)
    assert [r["minimum_coverage"] for r in s] == pytest.approx([8/15,.58,.60,.55,.40])
    assert [r["coverage_gap_pp"] for r in s] == pytest.approx([80/3,6,0,15,40])
    assert s[2]["coverage_gini"] == 0
    assert s[2]["relative_efficiency_loss"] == pytest.approx(2/9)


@pytest.mark.parametrize("values,expected", [
    ([],None), ([0,0],None), ([.2],0), ([.6]*5,0),
    ([0,1,0],2/3), ([.8,.2,.5],4/15)])
def test_gini(values, expected):
    assert coverage_gini(values) == pytest.approx(expected)


@pytest.mark.parametrize("value", [nan, None, -1, 1.01])
def test_invalid(value):
    with pytest.raises(ValueError):
        coverage_gini([value])


def test_empty_denominators():
    s, detail = evaluate([replace(A[0],required_hours=0)],0)
    for key in ("coverage_gini","coverage_gap_pp","minimum_coverage",
                "relative_efficiency_loss","budget_utilisation"):
        assert s[0][key] is None
    assert detail[0]["unmet_fraction_addressed"] is None
    assert detail[0]["final_coverage"] is None
    s, _ = evaluate([A[1]],0)
    assert s[0]["minimum_coverage"] == 0
    assert s[0]["coverage_gini"] is None


def test_mixed_and_excess():
    s, _ = evaluate([replace(A[0],required_hours=0),A[1],replace(A[2],existing_hours=160)],180)
    for r in s:
        assert r["eligible_districts"] == 2
        assert r["minimum_coverage"] == 1
        assert r["budget_utilisation"] == .5
        assert r["unused_hours"] == 90


@pytest.mark.parametrize("seed", range(10))
def test_pairwise_and_accounting(seed):
    rows = [d for d,_ in generate(seed)]
    for budget in (100,6000,500000):
        summaries, detail = evaluate(rows,budget,alpha=.25)
        assert summaries == evaluate(reversed(rows),budget,.25)[0]
        for r in summaries:
            group = [d for d in detail if d["rule"] == r["rule"]]
            c = [d["final_coverage"] for d in group]
            g = sum(abs(x-y) for x in c for y in c)/(2*len(c)*sum(c))
            assert r["coverage_gini"] == pytest.approx(g,abs=1e-12)
            assert r["remaining_hours"] == pytest.approx(sum(d.unmet for d in rows)-r["allocated_hours"])
            assert r["remaining_hours"] == pytest.approx(r["capacity_blocked_hours"]+r["deliverable_unfunded_hours"])
            assert r["relative_efficiency_loss"] == pytest.approx(1-r["benefit_units"]/r["optimal_benefit"])
            assert r["budget_utilisation"] == pytest.approx(1-r["unused_hours"]/budget)


def test_ceiling():
    rows = [d for d,_ in generate()]
    ceiling = min((d.existing_hours+d.cap)/d.required_hours for d in rows)
    assert ceiling == pytest.approx(.19)
    assert [r["minimum_coverage"] for r in evaluate(rows,6000)[0]] == pytest.approx([ceiling]*4+[.13])


def test_exports(tmp_path):
    for name, records in reports().items():
        write_csv(tmp_path/name,records)
        assert (tmp_path/name).read_text() == (Path(__file__).resolve().parents[1]/"data"/name).read_text()
