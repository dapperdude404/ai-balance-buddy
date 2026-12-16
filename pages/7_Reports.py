import streamlit as st
from ml.reporting import assessment_pdf,synthetic_csv
st.title("Reports & research exports")
st.info("Only synthetic research datasets are exported. No participant database is connected.")
result=st.session_state.get("result_v3")
if result:
    st.download_button("Download assessment PDF",assessment_pdf(result["score"],result["probabilities"]),"balance-assessment.pdf","application/pdf")
else:
    st.caption("Complete the assessment to generate a PDF.")
n=st.selectbox("Synthetic sample count",[100,400,1000])
st.download_button("Download synthetic CSV",synthetic_csv(n),"synthetic-research.csv","text/csv")
