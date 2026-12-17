# Model and data dictionary

One period is a fictional month. Each additional service hour costs one budget unit. Hours are divisible and districts independent. Each district has fixed additional capacity and a constant positive marginal benefit. No spillovers, diminishing returns or investment in capacity are modelled.

## Synthetic scenario

lab/scenarios.py uses a dedicated Python random generator with seed 20261217 and 12 districts. All random draws below are discrete uniform, inclusive and independent by design. Derived quantities share inputs. Ranges are teaching choices without population calibration.

| Field | Definition |
|---|---|
| district_id | Unique fictional SIM identifier |
| population | 10–100 thousand residents in steps of 1,000 |
| burden_rate | 4–20% of residents, whole percentage steps |
| hours_per_case | 0.5, 1 or 1.5 hours per affected resident |
| required_hours | Population × burden rate × intensity |
| existing_hours | 10–85% of requirement, whole percentage steps |
| additional_capacity | 5–80% of requirement, whole percentage steps |
| deprivation_index | 0–1 in hundredths, higher means more deprivation |
| access_index | 0–1 in hundredths, higher means easier access |
| benefit_per_hour | 1–5 hypothetical comparable units per hour |
| uncertainty | 5–25% relative variation parameter, whole percentage steps |
| unmet_hours | max(0, requirement − existing service) |
| useful_cap | Smaller of unmet hours and additional capacity |
| seed | Scenario seed for reproduction |

Generated service quantities are recorded to hundredths of an hour. Access and uncertainty are reserved for sensitivity studies and have no effect on baseline allocations. Existing service is a supply measure. Utilisation is not used as a proxy for need. The worked cases specify needs directly with neutral access 0.5 and zero uncertainty.

## Decision rules

lab/allocation.py accepts District records, a finite nonnegative budget B, rule and α in [0,1]. The demo uses B = 6,000 hours and α = 1 for the generated scenario. The allocation export has one row per rule with the budget, applicable α, hours by district ID and unused hours.

For cap M and unmet hours U, distribute T = min(B, ΣM). Unused hours equal B − T. For each weighted rule, xᵢ = min(Mᵢ, λwᵢ), choosing λ to allocate T. Fix all capped shares and redistribute the balance using the original weights. Zero caps are ineligible.

| Rule | Priority | Interpretation |
|---|---|---|
| equal | 1 | Equal district claims |
| population | Population | Equal additional hours per person before caps |
| need | U | Equal fraction of unmet need addressed before caps |
| deprivation | U × (1 + α × deprivation) | Explicit extra priority, potentially double counting disadvantage |
| benefit | Descending marginal benefit | Maximise Σ benefitᵢ × xᵢ under caps and budget |

Within exact benefit ties use capped equal shares. Moving any feasible hour from a lower to a higher coefficient improves the objective, which justifies the ranking rule under constant returns. Unequal coefficients can leave some districts unserved. No universal fairness ranking follows.

## Research connections

[Thomson on claims problems](https://www.sciencedirect.com/science/article/pii/S0165489602000707) motivates capped awards. [Kuppler et al.](https://arxiv.org/abs/2105.01441) motivates distinguishing distributive principles from classification criteria. [Obermeyer et al.](https://pubmed.ncbi.nlm.nih.gov/31649194/) illustrates proxy risk. These sources inform the design and do not validate the synthetic parameters.
