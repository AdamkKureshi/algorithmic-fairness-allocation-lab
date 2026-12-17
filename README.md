# Algorithmic Fairness & Resource Allocation Lab

**Who receives the next hour of community healthcare?** Five rules distribute the same monthly budget across fictional districts. Change the distribution principle, examine who gains coverage and see where delivery capacity limits the effect of extra funding.

**P02 · [v0.1.0](https://github.com/AdamkKureshi/algorithmic-fairness-allocation-lab/releases/tag/v0.1.0) · Research prototype · Synthetic data only**

[Teaching notebook](notebooks/allocation.ipynb) · [Research framework](research/framework.md) · [Literature review](research/literature.md) · [Verification](research/release-review.md)

![Dashboard comparing minimum coverage, hypothetical benefit and coverage inequality across five rules](assets/overview.png)

## A result to investigate

In the 12-district example, SIM-11 can provide at most 409.5 existing hours plus 189 extra hours against a requirement of 3,150. Its ceiling is 19%. Four rules reach that minimum across districts. Their distributions still differ.

| Rule | Minimum coverage | District coverage Gini | Modelled benefit |
|---|---:|---:|---:|
| Equal shares | 19% | 0.2678 | 18,878.04 |
| Population | 19% | 0.2711 | 18,902.08 |
| Unmet need | 19% | 0.2355 | 18,282.43 |
| Deprivation priority | 19% | 0.2347 | 18,183.63 |
| Maximum benefit | 13% | 0.2846 | 30,000.00 |

The last rule assigns all 6,000 hours to three districts. Choosing whether aggregate benefit justifies that concentration requires an explicit ethical judgement. Benefit coefficients are illustrative.

## Run locally

Tested on Windows with Python 3.13. From the project root in PowerShell, use a short virtual environment path to avoid long Windows filenames.

```powershell
$envPath = Join-Path $env:TEMP 'p02-lab'
python -m venv $envPath
$py = Join-Path $envPath 'Scripts/python.exe'
& $py -m pip install -r requirements.txt
& $py -m streamlit run app.py --server.address 127.0.0.1
```

Open the local URL printed in the terminal. Press Ctrl+C to stop. The Windows launcher uses the current Python installation, so ensure it has the application dependencies. There is no hosted demo.

## Try a controlled comparison

1. Select case A and inspect Deprivation priority. Move α from 0 to 1. Minimum coverage rises from 28.57% to 40%.
2. Repeat in D. Minimum coverage falls from 60% to 55%. Inspect Districts to see who benefits.
3. Reset and explore the budget sweep from zero to 150% of current hours. Try raising SIM-11 capacity. A higher ceiling may still be unaffordable.
4. Download the scenario ZIP for effective inputs, settings, strategy and district tables, and the sweep. Only one district override is active at once. Changes stay in the session.

![Budget sensitivity curves showing a capacity ceiling in the seeded example](assets/sensitivity.png)

## Reproduce and verify

Use the same PowerShell session. Run tests before regenerating the reference CSVs.

```powershell
& $py -m pip install -r requirements-dev.txt -r requirements-notebook.txt
& $py -m pip check
& $py -m pytest -q
& $py tools/check_notebook.py
& $py -m lab.demo
& $py -m lab.report
```

The final two commands overwrite the four synthetic reference files in [data](data). The [notebook](notebooks/allocation.ipynb) includes saved outputs. Its checker executes in a fresh kernel without changing the file unless passed `--save`.

## Research and implementation

| Question | Implementation | Evidence |
|---|---|---|
| Where do the inputs come from? | [Seeded generator](lab/scenarios.py) and [validation](lab/model.py) | [Data dictionary](research/model.md) |
| How do constrained awards work? | [Allocation engine](lab/allocation.py) | [Worked examples](research/examples.md) |
| How are outcomes measured? | [Evaluation](lab/metrics.py) | [Formulas and edge cases](research/metrics.md) |
| How are scenarios compared? | [Dashboard calculations](lab/dashboard.py) and [Streamlit interface](app.py) | [Tests](tests) |

The rules prescribe awards. Metrics describe their consequences. No predictive model is fitted. Fixed capacity, equal unit costs, divisible hours and constant benefits limit interpretation. District averages conceal differences within communities. No patient, employer or administrative records are used. Software verification cannot establish clinical validity or public acceptance.

The [proposed behavioural study](research/protocol.md) would investigate fairness judgements and explanations. Future research could examine uncertain inputs, diminishing returns and explicit minimum guarantees. No participants have been recruited.

## Contribution and AI assistance

Adam Kureshi approved the research charter, scope, decisions D01–D20 and staged development through Stage 4.1. Codex assisted with research synthesis, drafted examples and documentation, implemented the software and notebook, and ran verification. The materials do not claim independent programming mastery or empirical findings.

## Licence

Project-owned software and associated documentation are available under the [MIT License](LICENSE). Third-party dependencies and referenced publications retain their respective rights and licences.
