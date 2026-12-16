import streamlit as st
from storage_v3 import connect,identity_key,save,history,delete_history
st.title("Private student account")
st.info("Optional research-demo history. Scores are not validated diagnoses.")
try:
    enabled=st.secrets.get("ENABLE_PRIVATE_HISTORY",False) is True
    dsn=st.secrets.get("DATABASE_URL","")
except Exception:
    enabled=False
    dsn=""
if not enabled or not dsn:
    st.warning("Private storage is disabled until administrator configuration and research approval.")
    st.stop()
if not st.user.is_logged_in:
    if st.button("Sign in securely"): st.login()
    st.stop()
if st.button("Sign out"):
    st.session_state.pop("assessment_v3",None)
    st.session_state.pop("result_v3",None)
    st.logout()
try:
    owner=identity_key(st.user.get("iss"),st.user.get("sub"))
except ValueError:
    st.error("Identity provider did not supply required claims.")
    st.stop()
st.caption("Only score, model probabilities, consent version and timestamp are saved. No raw survey answers are stored here.")
consent=st.checkbox("I voluntarily agree to save this assessment in my private history.")
result=st.session_state.get("result_v3")
try:
    if st.button("Save current assessment",disabled=not consent or not result):
        with connect(dsn) as conn:
            save(conn,owner,result["score"],result["probabilities"],consent)
        st.success("Saved.")
    with connect(dsn) as conn:
        rows=history(conn,owner)
    st.dataframe([{"Date":r[0],"Score":r[1],"Probabilities":str(r[2])} for r in rows])
    confirm=st.checkbox("Confirm deletion of all my saved assessment history.")
    if st.button("Delete my history",disabled=not confirm):
        with connect(dsn) as conn:
            delete_history(conn,owner)
        st.rerun()
except Exception:
    st.error("Private storage unavailable. Contact the administrator.")
