# Fairness and efficiency exercises

Use python -m lab.report to regenerate the two metrics CSVs. Cases A and D use the [worked inputs](examples.md). Synthetic uses seed 20261217 and 6,000 monthly hours. Each case compares five policies under identical conditions. Deprivation uses α = 1. All examples are synthetic.

## Reading the exports

Join district_metrics.csv to strategy_metrics.csv on case and rule within this run. For additional scenarios keep the seed, budget and policy settings with each run. Hours are monthly, fractions range from 0 to 1, and coverage_gap_pp is in percentage points. Empty fields denote undefined ratios or inapplicable α. Preserve actual zeros.

For requirement N, existing provision S, population P, unmet U = max(0,N−S), useful cap M and award x, calculate the following.

| District indicator | Calculation | Interpretation |
|---|---|---|
| hours_per_1000 | 1000x/P | Additional hours per thousand residents |
| existing_coverage | min(N,S)/N | Initial fraction served |
| final_coverage | min(N,S+x)/N | Final fraction served |
| unmet_fraction_addressed | x/U | Fraction of previous shortfall closed |
| remaining_hours | U−x | Outstanding need |
| capacity_blocked_hours | U−M | Shortfall impossible to serve under present capacity |
| deliverable_unfunded_hours | M−x | Remaining useful capacity under this allocation |
| benefit_units | b × x | Additional hypothetical benefit |

Each strategy sums hours and benefits. For positive-need districts, take the minimum final coverage and 100 times the range. Districts receive equal weight. Relative Gini is the sum of absolute differences over all ordered pairs divided by 2n times the sum of coverages. The implementation sorts coverages and weights rank i by 2i−n−1 (one-based), dividing by n times the sum. No finite-sample correction is applied. Gini measures relative dispersion and says nothing about adequacy by itself.

Budget utilisation is total awards divided by available hours. Relative efficiency loss is (optimal benefit − observed benefit) / optimal benefit, where the benchmark uses the same caps and budget. This measures foregone modelled benefit under one objective. It cannot establish which policy is ethically preferable.

Zero need excludes a district from coverage statistics. Zero unmet need makes the fraction addressed undefined. With no eligible districts all three coverage summaries are undefined. If all eligible districts have zero coverage, minimum and gap equal zero while Gini is undefined. Zero budget or zero optimal benefit leaves its respective ratio undefined.

## Exercise 1 · District and system accounting

In A, deprivation weighting allocates (6,36,18). How much of A's shortfall closes? What fraction of the whole budget is used?

A has 1,000 people, 60 required hours, 30 existing and 10 additional capacity. Six hours means 6 per 1,000. Coverage rises from 30/60 = 50% to 36/60 = 60%. The allocation addresses 6/30 = 20% of unmet need. Of 24 remaining hours, 20 are blocked by capacity and 4 could still be delivered. Across districts, 60/60 = 100% of the budget is used. Remaining need is 210 − 60 = 150 hours, split into 20 blocked and 130 deliverable but unfunded.

## Exercise 2 · Calculate inequality and efficiency

With final coverages (0.60, 0.40, 0.52), compute minimum, gap and Gini before consulting the export.

Minimum is 40%. The range is 20 percentage points. The three unordered differences are 0.20, 0.08 and 0.12. Counting each once gives Gini = 0.40 / (3 × 1.52) = 0.08772. Benefit is 6 × 2 + 36 × 1 + 18 × 3 = 102. The benchmark gives 180, so loss is 78/180 = 43.33%. This rule has the highest minimum of the five in A.

## Exercise 3 · Does deprivation priority always improve the minimum?

In D compare need awards (20,40,60) with deprivation awards (30,45,45). Add existing hours (40,80,120) and divide by (100,200,300). Need gives (60%,60%,60%), Gini 0 and benefit 280. Deprivation gives (70%,62.5%,55%), Gini 0.30/5.625 = 0.05333 and benefit 255. Priority improves X by 10 points while reducing the minimum by 5 points. Which outcome matters depends on whose disadvantage is being prioritised.

## Exercise 4 · Diagnose the synthetic ceiling

SIM-11 starts at 409.5/3150 = 13%. Even with unlimited additional budget its cap of 189 hours limits coverage to 598.5/3150 = 19%. Hence no feasible minimum can exceed 19%. Four rules attain this bound. Benefit maximisation leaves SIM-11 at 13%. This establishes a ceiling for one scenario without implementing a general maximin solver.

All rules leave 37,024.4 hours unmet. Of these, 11,440.9 exceed delivery capacity and 25,583.5 are deliverable but unfunded. This is an accounting split under fixed caps. It cannot estimate the cost or causal effect of expanding capacity.

## Verification

Run python -m pytest -q. Stage 3 adds 26 tests to the 39 baseline tests. The independent pairwise Gini calculation checks 10 seeds × 3 budgets × 5 policies, including order invariance and resource reconciliation. Other checks cover the hand examples, zero denominators, excess budget, invalid coverage values, the synthetic ceiling and reproducibility of both CSVs. The Stage 2 independent solver tests continue to check the benefit benchmark. This is software verification on synthetic data.
