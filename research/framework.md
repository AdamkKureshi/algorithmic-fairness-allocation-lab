# From a service requirement to a decision

**Question.** When monthly hours are scarce, how do changes in the allocation rule alter coverage, inequality and modelled benefit under fixed delivery limits?

```mermaid
flowchart LR
  A[Population and burden] --> B[Required hours]
  B --> C[Unmet need]
  D[Current services] --> C
  C --> E[Useful capacity]
  F[Delivery limit] --> E
  E --> G[Constrained allocation]
  H[Budget and priority rule] --> G
  G --> I[Coverage and inequality]
  G --> J[Hypothetical benefit]
  I -. proposed study .-> K[Human judgements]
  J -. proposed study .-> K
```

## Model specification

For district i, population P, burden rate r and intensity h give monthly need N = Prh. Existing hours S leave U = max(0,N−S). Capacity C limits the useful award to M = min(U,C). One hour costs one unit everywhere. Given budget B, awards satisfy 0 ≤ xᵢ ≤ Mᵢ and sum to T = min(B, ΣMᵢ). Report B−T as unused.

For equal, population, need and deprivation priority, set weights to 1, P, U and U(1+αD), respectively. Here D is deprivation and 0 ≤ α ≤ 1. Choose a common scale λ so Σ min(Mᵢ, λwᵢ) = T. Fix saturated awards and divide the remainder proportionally using original weights. Positive caps have positive weights. The summed awards increase continuously to total capacity, giving a feasible award vector even where λ is nonunique.

For efficiency, maximise Σbᵢxᵢ with positive constant marginal benefits b. A feasible transfer from a lower to a higher coefficient increases benefit by the coefficient difference per hour. Allocate in descending order and divide ties by capped equal awards. This reasoning depends on divisible, independent resources and constant returns.

## Evaluation and identification

For N > 0, c = min(N,S+x)/N. For U > 0, q = x/U. With S ≤ N, c = S/N + q(1−S/N). Thus equal q need not equalise c. Report minimum c, range in percentage points and relative Gini across equally weighted eligible districts. Report benefit loss relative to the feasible benefit maximum when positive.

Remaining need U−x equals (U−M) + (M−x). These terms measure capacity-blocked and deliverable but unfunded hours. Summing gives ΣU−T for every rule. Under fixed inputs this total cannot distinguish strategies. The minimum of district ceilings min(1,(S+M)/N) bounds minimum coverage from above. A policy attaining the bound certifies feasibility for that scenario. A binding budget may make it unattainable elsewhere.

## Comparison design

Hold inputs fixed across policies and vary one factor at a time. Use cases A and D for manual checks. Use seed 20261217, B = 6000 and α = 1 for the reference run. Sweep 0–150% of B in 10% increments. At B = 0 the grid collapses to one value. Other seeds are sensitivity cases without a sampling frame. The models describe and prescribe. They perform no prediction or causal inference.

[Input definitions](model.md) · [Worked calculations](examples.md) · [Metrics and undefined cases](metrics.md) · [Research basis](literature.md)
