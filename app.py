"""P02 local interactive allocation lab."""
from dataclasses import replace
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from lab.dashboard import LABELS, COLORS, archive, ceiling, compare
from lab.scenarios import A, D, generate

st.set_page_config(page_title="P02 · Allocation lab", layout="wide")
st.markdown("""<style>
.block-container{padding-top:3.7rem;max-width:1500px}
h1{letter-spacing:-.04em}
[data-testid="stMetric"]{background:#f1f6f6;padding:12px 16px;border-radius:10px}
[data-testid="stMetricValue"]{font-size:1.65rem}
@media(max-width:600px){
[role="tablist"]{flex-wrap:wrap;gap:0 14px;height:auto}
[role="tab"] p{font-size:12px}
}
</style>""", unsafe_allow_html=True)


def show(fig, key, height=350):
    fig.update_layout(height=height, margin=dict(l=12,r=24,t=12,b=48),
                      legend=dict(orientation="h", y=-.30), font_color="#20384C",
                      plot_bgcolor="white", hovermode="closest")
    fig.update_yaxes(gridcolor="#E3EAED", automargin=True)
    fig.update_xaxes(automargin=True)
    st.plotly_chart(fig, use_container_width=True, theme=None, key=key,
                    config={"displaylogo":False, "responsive":True})


def fmt(x, spec=".1%"):
    return "—" if pd.isna(x) else format(x, spec)


CASES = ["Synthetic · 12 districts","A · Capacity limits","D · Equal starting coverage"]


def reset():
    st.session_state.clear()
    st.session_state.update(case=CASES[0], seed=20261217, alpha=1., focus="need",
                            editing=False, outcome="Minimum coverage")
    for label, hours in zip(CASES, (6000, 60, 120)):
        st.session_state["budget"+label] = hours


with st.sidebar:
    st.caption("P02  /  RESEARCH PROTOTYPE")
    st.header("Scenario")
    case = st.selectbox("District set", CASES, key="case")
    seed = None
    if case.startswith("Synthetic"):
        seed = st.number_input("Random seed", 0, 999999999, 20261217, key="seed")
        rows = tuple(d for d,_ in generate(seed))
        default = 6000
    else:
        rows, default = (A,60) if case.startswith("A") else (D,120)
    budget = st.number_input("Additional hours per month", 0, 1000000, default, key="budget"+case)
    alpha = st.slider("Deprivation weight α", 0., 1., 1., .05, key="alpha",
                      help="At 0, priority matches unmet need. At 1, maximum deprivation doubles the weight.")
    rule = st.selectbox("Inspect strategy", list(LABELS), index=2, format_func=LABELS.get, key="focus")
    with st.expander("Adjust one district"):
        selected = st.selectbox("District", [d.district_id for d in rows])
        edit = st.checkbox("Apply changes", key="editing")
        if edit:
            d = next(d for d in rows if d.district_id == selected)
            fields = dict(required_hours="Required hours", existing_hours="Existing hours",
                          additional_capacity="Additional capacity", deprivation_index="Deprivation",
                          benefit_per_hour="Benefit per hour")
            changes = {k: st.number_input(label, .01 if k=="benefit_per_hour" else 0.,
                       1. if k=="deprivation_index" else 1e7, float(getattr(d,k)),
                       key=f"{case}-{seed}-{selected}-{k}") for k,label in fields.items()}
            rows = tuple(replace(r, **changes) if r==d else r for r in rows)
            st.caption("Only this district is changed. Uncheck to restore the original inputs.")
    st.button("Reset scenario", use_container_width=True, on_click=reset)

tables = compare(rows, budget, alpha)
summary = tables["strategies"].set_index("rule")
details = tables["districts"]
focus = summary.loc[rule]
districts = details[details.rule==rule]
settings = dict(case=case, seed=seed, budget=budget, alpha=alpha, focus=rule,
                edited_district=selected if edit else None, synthetic=True)
with st.sidebar:
    st.divider()
    st.download_button("Download scenario ZIP", archive(tables, settings), "P02-synthetic.zip",
                       "application/zip", type="primary", use_container_width=True)
    st.caption("Effective inputs, settings, all five strategies, district results and budget sweep.")

st.caption("P02   /   ALGORITHMIC FAIRNESS     •     SYNTHETIC DATA ONLY")
st.title("Community health allocation lab")
st.write("How does the choice of rule change who receives scarce service hours?")
st.caption(f"{case}  ·  {budget:,} additional hours  ·  {LABELS[rule]}  ·  α = {alpha:.2f}"
           + (f"  ·  {selected} edited" if edit else ""))
for col, label, key, spec in zip(st.columns(4),
        ["Minimum coverage","Coverage Gini","Modelled benefit","Unused hours"],
        ["minimum_coverage","coverage_gini","benefit_units","unused_hours"],
        [".2%",".4f",",.2f",",.2f"]):
    col.metric(label, fmt(focus[key],spec))
limit, name = ceiling(rows)
if limit is not None and limit < 1:
    st.info(f"{name} can reach at most {limit:.2%} coverage with current capacity. "
            "This bounds the minimum for every strategy, even with more funding.")
if focus.unused_hours > 0:
    st.warning("Available hours exceed useful delivery capacity. The balance stays unallocated.")

overview, local, sensitivity, methods = st.tabs(["Compare strategies","Districts","Budget sensitivity","Methods & data"])
with overview:
    left, right = st.columns([1.2,1])
    with left:
        st.subheader("Coverage and benefit")
        fig = go.Figure()
        for i,(k,r) in enumerate(summary.iterrows()):
            fig.add_scatter(x=[r.benefit_units], y=[r.minimum_coverage], mode="markers",
                            name=LABELS[k], marker=dict(color=COLORS[k],size=17-i*2,
                            symbol=["circle","square","diamond","cross","star"][i]),
                            hovertemplate=LABELS[k]+"<br>%{x:,.2f} units · %{y:.2%}<extra></extra>")
        fig.update_xaxes(title="Hypothetical benefit units")
        fig.update_yaxes(title="Minimum coverage", tickformat=".1%")
        show(fig,"trade")
        st.caption("Each point represents a rule. Coincident outcomes overlap. The table shows every value.")
    with right:
        st.subheader("Coverage inequality")
        vals = summary.coverage_gini
        if vals.isna().all():
            st.info("Gini is undefined when all coverage is zero.")
        else:
            fig = go.Figure(go.Bar(y=list(LABELS.values()), x=vals.tolist(), orientation="h",
                marker_color=list(COLORS.values()), text=[fmt(v,".4f") for v in vals],
                textposition="outside", cliponaxis=False))
            fig.update_xaxes(title="District Gini",range=[0,max(.1,vals.max()*1.35)])
            fig.update_yaxes(autorange="reversed")
            show(fig,"gini")
        st.caption("Lower values mean more equal coverage. Equal coverage can still be inadequate.")
    view = summary.rename(index=LABELS)
    columns = {"minimum_coverage":("Minimum",".2%"),"coverage_gap_pp":("Gap (pp)",".2f"),
               "coverage_gini":("Gini",".4f"),"benefit_units":("Benefit",",.2f"),
               "relative_efficiency_loss":("Benefit loss",".2%"),"budget_utilisation":("Used",".2%")}
    st.table(pd.DataFrame({label:view[k].map(lambda x:fmt(x,spec)) for k,(label,spec) in columns.items()}).rename_axis("Strategy"))
    st.caption("Loss is relative to maximum modelled benefit. pp = percentage points. A dash indicates an undefined ratio.")
with local:
    st.subheader("Additional service hours")
    fig = go.Figure()
    for k in LABELS:
        group = details[details.rule==k]
        fig.add_bar(x=group.district_id.tolist(), y=group.allocated_hours.tolist(),
                    name=LABELS[k], marker_color=COLORS[k])
    show(fig,"allocations")
    st.subheader(LABELS[rule]+" · Service coverage")
    ids = districts.district_id.tolist()
    fig = go.Figure()
    for key,label,color in [("existing_coverage","Existing","#9EAFBF"),("final_coverage","Final",COLORS[rule])]:
        fig.add_bar(x=ids,y=districts[key].tolist(),name=label,marker_color=color)
    fig.update_yaxes(tickformat=".0%",range=[0,1.05])
    show(fig,"coverage")
    st.subheader("Remaining need in hours")
    fig = go.Figure()
    for key,label,color in [("deliverable_unfunded_hours","Deliverable but unfunded","#00796D"),
                            ("capacity_blocked_hours","Beyond capacity","#D18338")]:
        fig.add_bar(x=ids,y=districts[key].tolist(),name=label,marker_color=color)
    fig.update_layout(barmode="stack")
    show(fig,"remaining")
    st.caption(f"{focus.capacity_blocked_hours:,.2f} hours exceed capacity. "
               f"{focus.deliverable_unfunded_hours:,.2f} hours remain deliverable but unfunded.")
    st.dataframe(districts.drop(columns=["rule","budget","alpha"]),hide_index=True,use_container_width=True)
with sensitivity:
    st.subheader("How does the budget change outcomes?")
    options = {"Minimum coverage":"minimum_coverage","Coverage Gini":"coverage_gini",
               "Modelled benefit":"benefit_units","Remaining hours":"remaining_hours"}
    metric = st.selectbox("Outcome",list(options),key="outcome")
    sweep = tables["budget_sweep"]
    fig = go.Figure()
    for k in LABELS:
        group = sweep[sweep.rule==k]
        fig.add_scatter(x=group.budget.tolist(),y=group[options[metric]].tolist(),
                        name=LABELS[k],line_color=COLORS[k],mode="lines+markers")
    fig.add_vline(x=budget,line_dash="dot",line_color="#455869")
    fig.update_xaxes(title="Additional hours per month")
    fig.update_yaxes(title=metric,tickformat=".0%" if metric=="Minimum coverage" else None)
    show(fig,"sweep",420)
    st.caption("The dotted line marks your budget. Districts and weights stay fixed. "
               "Overlapping curves indicate matching results. A zero budget produces a single point per rule.")
    st.dataframe(sweep[["budget","rule",options[metric]]],hide_index=True,use_container_width=True)
with methods:
    st.subheader("Effective district inputs")
    st.dataframe(tables["inputs"],hide_index=True,use_container_width=True)
    st.write("These simulated comparisons describe a model, not observed health outcomes or public preferences. "
             "No rule is universally preferred. Coverage is measured across districts with equal district weights.")
    for key,title in [("model","Allocation rules and assumptions"),("metrics","Metric definitions and worked examples")]:
        with st.expander(title):
            content = (Path(__file__).parent/"research"/(key+".md")).read_text(encoding="utf8")
            st.markdown(content.replace("[worked inputs](examples.md)", "worked inputs below"))
    with st.expander("Worked inputs"):
        st.markdown((Path(__file__).parent/"research/examples.md").read_text(encoding="utf8"))
    for col,key in zip(st.columns(2),["strategies","districts"]):
        col.download_button("Download "+key+" CSV",tables[key].to_csv(index=False),
                            "P02-"+key+".csv","text/csv")
st.caption("Research prototype · Fictional districts · Hypothetical benefits · No personal data required")
