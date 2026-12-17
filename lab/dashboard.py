"""Scenario comparisons and session-only downloads."""
from dataclasses import asdict
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
import json
import pandas as pd

from .metrics import evaluate

LABELS = dict(equal="Equal shares", population="Population", need="Unmet need",
              deprivation="Deprivation priority", benefit="Maximum benefit")
COLORS = dict(zip(LABELS, ["#52647A", "#3565B7", "#00796D", "#884E9E", "#BE561C"]))


def ceiling(rows):
    limits = [(min(1, (d.existing_hours+d.cap)/d.required_hours), d.district_id)
              for d in rows if d.required_hours]
    return min(limits, default=(None, None))


def compare(rows, budget, alpha):
    summary, detail = evaluate(rows, budget, alpha)
    levels = sorted({budget, *(budget*i/10 for i in range(16))})
    sweep = [record for b in levels for record in evaluate(rows, b, alpha)[0]]
    return {"inputs": pd.DataFrame([asdict(d) for d in rows]),
            "strategies": pd.DataFrame(summary), "districts": pd.DataFrame(detail),
            "budget_sweep": pd.DataFrame(sweep)}


def archive(tables, settings):
    stream = BytesIO()
    with ZipFile(stream, "w", ZIP_DEFLATED) as out:
        out.writestr("settings.json", json.dumps(settings, indent=2))
        for name, frame in tables.items():
            out.writestr(name+".csv", frame.to_csv(index=False))
        out.writestr("README.txt", "Synthetic monthly service hours. Use inputs.csv as the "
                     "effective scenario including edits. Blank ratios are undefined. "
                     "Coverage and loss are fractions, gap is in percentage points. "
                     "Benefits are hypothetical. No empirical or clinical validation.")
    return stream.getvalue()
