from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from lab.dashboard import archive, ceiling, compare
from lab.scenarios import A, D, generate
from lab.report import reports


@pytest.mark.parametrize("case,rows,budget", [
    ("A", A, 60), ("D", D, 120), ("Synthetic", tuple(d for d,_ in generate()), 6000)])
def test_download(case, rows, budget):
    tables = compare(rows, budget, 1.)
    settings = dict(case=case, budget=budget)
    with ZipFile(BytesIO(archive(tables, settings))) as zipped:
        assert json.loads(zipped.read("settings.json")) == settings
        for name, frame in tables.items():
            actual = pd.read_csv(zipped.open(name+".csv"))
            pd.testing.assert_frame_equal(actual, frame, check_dtype=False)
    for key, records in zip(("strategies","districts"), reports().values()):
        expected = pd.DataFrame([r for r in records if r["case"]==case]).drop(columns="case")
        pd.testing.assert_frame_equal(tables[key], expected, check_dtype=False)
    sweep = tables["budget_sweep"]
    assert len(sweep)==80
    pd.testing.assert_frame_equal(sweep[sweep.budget==budget].reset_index(drop=True),
                                  tables["strategies"], check_dtype=False)


def widget(elements, label):
    return next(w for w in elements if w.label == label)


def test_interactions():
    app = AppTest.from_file(str(Path(__file__).parents[1]/"app.py"),default_timeout=30).run()
    assert not app.exception
    assert app.metric[0].value=="19.00%"
    assert len(app.get("plotly_chart"))==6
    assert len(app.get("download_button"))==3
    assert "SIM-11" in app.info[0].value
    widget(app.selectbox,"District set").select("A · Capacity limits").run()
    widget(app.selectbox,"Inspect strategy").select("deprivation").run()
    assert app.metric[0].value=="40.00%"
    app.slider[0].set_value(0.).run()
    assert app.metric[0].value=="28.57%"
    app.checkbox[0].check().run()
    widget(app.number_input,"Additional capacity").set_value(0.).run()
    assert app.metric[0].value=="33.33%"
    widget(app.number_input,"Additional hours per month").set_value(0).run()
    assert app.metric[2].value=="0.00"
    widget(app.number_input,"Additional hours per month").set_value(500).run()
    assert app.metric[3].value=="320.00"
    assert app.warning
    widget(app.selectbox,"Outcome").select("Coverage Gini").run()
    assert not app.exception
    app.button[0].click().run()
    assert not app.exception
    assert app.metric[0].value=="19.00%"
