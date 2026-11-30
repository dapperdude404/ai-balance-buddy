import streamlit as st
from train import train
from ml.what_if import simulate
st.title("What-if laboratory")
st.info("Hypothetical model sensitivity, not causal effects or validated outcomes.")
baseline=st.session_state.get("assessment_v3")
if baseline is None:
    st.warning("Complete the main assessment first.")
    st.stop()
@st.cache_resource
def load_model():
    return train(save=False)[0]
hours=st.slider("Weekly AI hours",0.,40.,float(baseline["Weekly_GenAI_Hours"]),.5)
fact=st.slider("Fact checking",1,5,int(baseline["Fact_Check_Freq"]))
editing=st.slider("Independent editing",1,5,int(baseline["Content_Mod_Rate"]))
result=simulate(load_model(),baseline,{"Weekly_GenAI_Hours":hours,"Fact_Check_Freq":fact,"Content_Mod_Rate":editing})
st.metric("Hypothetical score",result["after"],result["delta"])
st.caption("Baseline: "+str(result["before"]))

if st.button("Find hypothetical alternatives"):
    from ml.counterfactual import search
    rows=search(load_model(),baseline)
    if rows: st.dataframe(rows)
    else: st.info("No score-increasing alternative found in the bounded search.")
