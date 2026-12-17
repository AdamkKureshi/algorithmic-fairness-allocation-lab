# Worked examples

Read each triple in district order. Inputs are fictional. Benefit is the dot product of hours and coefficients.

| Case | Population | Required | Existing | Capacity | Deprivation | Benefit per hour |
|---|---|---|---|---|---|---|
| A · A/B/C | 1000/2000/3000 | 60/90/150 | 30/0/60 | 10/90/90 | 0/1/0 | 2/1/3 |
| D · X/Y/Z | 2000/3000/5000 | 100/200/300 | 40/80/120 | 60/120/180 | 1/0.5/0 | 1/2/3 |

| Rule | A, 60 hours | Benefit | D, 120 hours | Benefit |
|---|---|---:|---|---:|
| Equal | 10, 25, 25 | 120 | 40, 40, 40 | 240 |
| Population | 10, 20, 30 | 130 | 24, 36, 60 | 276 |
| Need | 60/7, 180/7, 180/7 | 120 | 20, 40, 60 | 280 |
| Deprivation (α = 1) | 6, 36, 18 | 102 | 30, 45, 45 | 255 |
| Benefit | 0, 0, 60 | 180 | 0, 0, 120 | 360 |

In A, equal shares start at 20. A can deliver only 10, so B and C split the leftover 10. Need weights are 30, 90, 90. With deprivation priority they become 30, 180, 90. Multiplying by 60/300 gives 6, 36, 18. Their benefit is 12 + 36 + 54 = 102.

In D, the unmet requirements are 60, 120, 180. The need rule meets one third of each, bringing all districts from 40% to 60% coverage. Deprivation weights become 120, 180, 180. Multiplying by 120/480 gives 30, 45, 45. X reaches 70% while Z reaches 55%. Giving priority to X therefore lowers the minimum coverage here. This illustrates a choice between two objectives in a constructed case.
