# Stage 2 verification

Run python -m pytest -q from the root. The initial Windows Python 3.13 run passed 39 tests. The test suite checks ten hand-derived allocations and benefits, repeated caps, ties, weight scaling, extreme populations, invalid inputs, zero need and capacity, seed repeatability and reference CSV reproduction.

For seeds 0–19, each with 12 districts, budgets are zero, 10%, 65%, 100% of useful capacity and capacity plus 100 hours. At each budget all five rules are tested for caps, nonnegativity, budget reconciliation and row-order independence. Setting α to zero must reproduce the need rule.

For each of those 100 cases SciPy HiGHS independently minimises negative benefit subject to identical bounds and budget. Compare objective values because tied optima can have different district awards. See [SciPy linprog](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html). The solver is used only in tests.

This verifies computations within the specified model. It provides no empirical validation of the population generator, benefits or fairness preferences. Coverage metrics, threshold guarantees and maximin optimisation are outside Stage 2.
