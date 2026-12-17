from dataclasses import replace
from math import fsum, inf, nan
from pathlib import Path
import pytest
from scipy.optimize import linprog

from lab.allocation import RULES, allocate
from lab.scenarios import A, D, generate
from lab.demo import comparison, write_csv


@pytest.mark.parametrize("rows,budget,expected,benefits", [
    (A, 60, [(10,25,25), (10,20,30), (60/7,180/7,180/7), (6,36,18), (0,0,60)],
     [120,130,120,102,180]),
    (D, 120, [(40,40,40), (24,36,60), (20,40,60), (30,45,45), (0,0,120)],
     [240,276,280,255,360]),
])
def test_worked(rows, budget, expected, benefits):
    for rule, hours, value in zip(RULES, expected, benefits, strict=True):
        result = allocate(rows, budget, rule)
        assert list(result.hours.values()) == pytest.approx(hours)
        assert sum(result.hours[d.district_id]*d.benefit_per_hour for d in rows) == pytest.approx(value)
        assert result.unused == 0


@pytest.mark.parametrize("seed", range(20))
def test_simulations(seed):
    rows = [d for d, _ in generate(seed)]
    capacity = fsum(d.cap for d in rows)
    for budget in (0, 0.1*capacity, 0.65*capacity, capacity, capacity+100):
        for rule in RULES:
            result = allocate(rows, budget, rule)
            assert result == allocate(reversed(rows), budget, rule)
            x = list(result.hours.values())
            assert all(0 <= a <= d.cap for a,d in zip(x, rows))
            assert fsum(x) == pytest.approx(min(budget, capacity), abs=1e-8)
            assert result.unused == pytest.approx(max(0, budget-capacity))
        assert allocate(rows, budget, "need") == allocate(rows, budget, "deprivation", 0)
        optimum = linprog([-d.benefit_per_hour for d in rows], A_ub=[[1]*len(rows)],
                          b_ub=[budget], bounds=[(0,d.cap) for d in rows], method="highs")
        assert optimum.success
        awards = allocate(rows, budget, "benefit").hours
        assert fsum(awards[d.district_id]*d.benefit_per_hour for d in rows) == pytest.approx(-optimum.fun)


def test_ties_and_caps():
    tied = [replace(d, benefit_per_hour=1) for d in A]
    assert allocate(tied, 60, "benefit").hours == {"A":10, "B":25, "C":25}
    assert allocate([replace(d, additional_capacity=c) for d,c in zip(A,[5,22,90])],
                    60, "equal").hours == {"A":5, "B":22, "C":33}
    assert allocate([replace(d,population=10*d.population) for d in D],120,"population") == allocate(D,120,"population")


@pytest.mark.parametrize("rule", RULES)
def test_zero_and_extreme(rule):
    empty = [replace(A[0],required_hours=0), replace(A[1],additional_capacity=0)]
    assert allocate(empty,10,rule).unused == 10
    rows = [replace(A[0],population=10**12), *A[1:]]
    assert sum(allocate(rows,60,rule).hours.values()) == pytest.approx(60)


@pytest.mark.parametrize("field,bad", [("population",0), ("population",True),
    ("required_hours",None), ("existing_hours",nan), ("deprivation_index",1.1),
    ("additional_capacity",-1), ("benefit_per_hour",0), ("district_id"," "), ("access_index",inf)])
def test_invalid_fields(field,bad):
    with pytest.raises(ValueError):
        replace(A[0], **{field:bad})


def test_invalid_requests():
    for args in [(A,-1,"equal"), (A,nan,"equal"), (A,1,"unknown"), (A,1,"need",2),
                 ([],10,"equal"), (A+A,10,"need")]:
        with pytest.raises(ValueError):
            allocate(*args)


def test_reproduction(tmp_path):
    assert list(generate()) == list(generate())
    assert list(generate(1)) != list(generate(2))
    rows, records = zip(*generate())
    assert len(rows) == 12
    for d,r in zip(rows,records):
        assert d.required_hours == pytest.approx(d.population*r["burden_rate"]*r["hours_per_case"])
    for name, data in [("synthetic_districts.csv",records), ("allocations.csv",comparison(rows,6000))]:
        write_csv(tmp_path/name,data)
        expected = Path(__file__).resolve().parents[1]/"data"/name
        assert (tmp_path/name).read_text() == expected.read_text()
