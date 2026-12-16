import streamlit as st
from ml.advanced import benchmark
st.title("Advanced ML laboratory")
st.warning("Synthetic pseudo-label reconstruction only. Nested tuning does not remove circularity of cluster-derived targets.")
@st.cache_data
def run(trials):
    return benchmark(trials=trials)
trials=st.slider("Optuna trials per outer fold",1,10,3)
if st.button("Run advanced benchmark"):
    with st.spinner("Training and tuning models..."):
        rows,meta=run(trials)
    st.dataframe(rows)
    st.json(meta)
