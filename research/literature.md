# Who should receive the next service hour?

## Scope and method

This focused narrative review informs the allocation model and proposed experiment. A targeted search on 17 December 2026 checked bibliographic records, abstracts and available texts for work on claims rules, distributive justice, healthcare proxies, priority setting and experimental judgements. Selection favoured sources with a specific design implication. The review does not estimate effects, establish novelty or claim systematic coverage. Numbers refer to the bibliography below.

## From entitlement to an allocation rule

When claims exceed available resources, proportional awards preserve relative claims while constrained equal awards initially treat claimants alike [1]. A district can be the claimant, yet a resident can also be the unit of moral concern. Equal hours per district and equal additional hours per resident therefore answer different questions. P02 adds a second ceiling to each claim, the district's delivery capacity. A low ceiling can prevent a disadvantaged district from benefiting, even when it receives the highest priority.

Kuppler and colleagues [2] connect fairness metrics to distributive principles. An error-rate comparison requires classifications and reference labels. Here the output is a continuous award and the policy question concerns who receives service. The relevant measurement choices include the denominator and whether districts or residents receive equal analytical weight. Equalising the share of unmet need addressed preserves some initial differences in coverage. Case A illustrates this directly.

## Need, access and the objective

WHO's discussion of universal coverage [3] connects choices about extending services with priority to disadvantaged populations. A coverage floor and a deprivation weight implement distinct commitments. The former imposes a threshold when feasible. The latter changes relative claims without guaranteeing any minimum. P02 implements the weight and measures the resulting minimum. A floor remains an extension.

Obermeyer and colleagues [4] showed how spending as a proxy for health needs contributed to racial bias in a specific US application. That result motivates the separation of required hours from delivered hours here. It supplies no estimate for a fictional district. Synthetic need can still reflect poor assumptions. Deprivation weighting may double count disadvantage when deprivation is already embedded in estimated requirements.

## Outcomes and judgements

Kern and colleagues [5] experimentally varied aspects of automated decision-making. This motivates controlling presentation and decision-maker identity when investigating public evaluations. P02 first compares distributions computationally. A subsequent [randomised study](protocol.md) would separate reactions to the allocation package from the effect of adding an explanation. Neither lower inequality nor a higher modelled benefit establishes public acceptance.

## Implications for software

The project reports district outcomes alongside aggregate measures, akin to the disaggregation principle in [Fairlearn MetricFrame](https://fairlearn.org/main/api_reference/generated/fairlearn.metrics.MetricFrame.html). It computes service measures directly from claims and awards. [SciPy linear programming](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) independently checks the ranking algorithm's optimal objective. The solver does not adjudicate the choice of objective.

## Bibliography

1. Thomson, W. (2003). [Axiomatic and game-theoretic analysis of bankruptcy and taxation problems: a survey](https://doi.org/10.1016/S0165-4896%2802%2900070-7). *Mathematical Social Sciences*, 45, 249–297.
2. Kuppler, M., et al. (2021). [Distributive Justice and Fairness Metrics in Automated Decision-making: How Much Overlap Is There?](https://arxiv.org/abs/2105.01441) arXiv preprint 2105.01441.
3. World Health Organization (2014). [Making fair choices on the path to universal health coverage](https://www.who.int/publications-detail-redirect/9789241507158). WHO Consultative Group on Equity and Universal Health Coverage.
4. Obermeyer, Z., et al. (2019). [Dissecting racial bias in an algorithm used to manage the health of populations](https://pubmed.ncbi.nlm.nih.gov/31649194/). *Science*, 366, 447–453.
5. Kern, C., et al. (2022). [Humans versus machines: Who is perceived to decide fairer? Experimental evidence on attitudes toward automated decision-making](https://doi.org/10.1016/j.patter.2022.100591). *Patterns*, 3, 100591.
