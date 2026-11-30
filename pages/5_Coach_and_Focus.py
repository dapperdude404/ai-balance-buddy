import time
import streamlit as st
st.title("Balance Coach & Focus")
st.caption("Independent study practice; no clinical advice.")
record=st.session_state.get("assessment_v3",{})
if record.get("Fact_Check_Freq",3)<3:
    st.write("Verify two AI-generated claims against independent sources.")
if record.get("Blank_Page_Paralysis",3)>3:
    st.write("Write an outline independently before using AI.")
st.write("Choose a single task and keep AI tools closed during your focus session.")
minutes=st.selectbox("Focus duration (minutes)",[15,25,45])
if st.button("Start focus session"):
    st.session_state.focus_end=time.time()+minutes*60
if st.button("Cancel session"):
    st.session_state.pop("focus_end",None)
@st.fragment(run_every=1)
def timer():
    end=st.session_state.get("focus_end")
    if end is not None:
        remaining=max(0,int(end-time.time()))
        st.metric("Time remaining",f"{remaining//60:02d}:{remaining%60:02d}")
        if remaining==0: st.success("Session complete. Review what you learned independently.")
timer()
