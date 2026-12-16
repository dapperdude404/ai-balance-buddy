"""AI Balance Buddy: synthetic research demo dashboard."""
import os
import numpy as np
import pandas as pd
import streamlit as st
from features import LEVELS,DISCIPLINES,encode,balance_score
from train import train
from survey_schema import encode_survey, SurveyValidationError, SCHEMA_VERSION
from ml.explainability import top_contributions, plot_contributions
st.set_page_config(page_title="AI Balance Buddy",page_icon="⚖️",layout="wide")
st.markdown("<style>.block-container{max-width:1200px;padding-top:2rem}[data-testid=stMetric]{border:1px solid #80808055;padding:16px;border-radius:16px}</style>",unsafe_allow_html=True)
LANG=st.sidebar.selectbox("Language / भाषा",["English","हिन्दी","Hinglish"],key="language_v3")
TRANSLATIONS={"Student assessment":["विद्यार्थी आकलन","Student assessment karein"],"Age":["आयु","Umar"],"Academic level":["शैक्षणिक स्तर","Padhai ka level"],"Discipline":["विषय","Subject"],"Weekly Gen-AI hours":["साप्ताहिक AI उपयोग के घंटे","Hafte mein AI ke ghante"],"Task delegation":["कार्य सौंपना","AI ko diye gaye kaam"],"Brainstorming":["विचार मंथन","Ideas banana"],"Full text drafting":["पूरा लेखन","Poora text likhna"],"Coding / debugging":["कोडिंग / त्रुटि सुधार","Coding / debugging"],"Self-regulation":["स्व-नियमन","Apni habits manage karein"],"Daily AI usage quota":["दैनिक AI उपयोग सीमा","Daily AI limit"],"AI-free task initiation":["AI के बिना कार्य शुरू करना","AI ke bina kaam shuru karna"],"Behavioral indicators (1–5)":["व्यवहार संकेतक (1–5)","Habits (1–5)"],"Iterative prompt complexity":["प्रॉम्प्ट जटिलता","Prompt complexity"],"Independent fact checking":["स्वतंत्र तथ्य जाँच","Khud facts check karna"],"Manual editing of AI content":["AI सामग्री का स्वयं संपादन","AI content khud edit karna"],"Difficulty starting without AI":["AI के बिना शुरू करने में कठिनाई","AI ke bina shuru karne mein dikkat"],"Anxiety during AI outages":["AI बंद होने पर चिंता","AI band hone par chinta"],"Perceived skill decline":["कौशल में कमी का अनुभव","Skills kam hone ka ehsaas"],"Late-night AI reliance":["देर रात AI पर निर्भरता","Raat mein AI par reliance"],"AI Balance Score":["AI संतुलन स्कोर","AI balance score"],"Predicted cohort":["अनुमानित समूह","Model ka predicted group"],"High-reliance probability":["उच्च निर्भरता की संभावना","High reliance ki probability"]}
def tr(label):
    return label if LANG=="English" else TRANSLATIONS.get(label,[label,label])[0 if LANG=="हिन्दी" else 1]
@st.cache_resource(show_spinner="Preparing synthetic research model...")
def model_and_report():
    return train(save=False)
st.title("⚖️ AI Balance Buddy 3.0")
st.caption("Advanced Intelligence development preview · schema "+SCHEMA_VERSION)
st.caption("Explainable machine learning for balanced Gen-AI use among university students")
st.info("Research demonstration using 400 **synthetic** student profiles. Scores are illustrative and not validated diagnoses. Survey responses are not stored.")
with st.sidebar:
    st.header(tr("Student assessment"))
    age=st.slider(tr("Age"),18,60,22)
    level=st.selectbox(tr("Academic level"),LEVELS)
    discipline=st.selectbox(tr("Discipline"),DISCIPLINES)
    hours=st.slider(tr("Weekly Gen-AI hours"),0.,40.,8.,.5)
    st.subheader(tr("Task delegation"))
    brainstorm=st.checkbox(tr("Brainstorming"),True)
    drafting=st.checkbox(tr("Full text drafting"))
    coding=st.checkbox(tr("Coding / debugging"))
    st.subheader(tr("Self-regulation"))
    quota=st.checkbox(tr("Daily AI usage quota"))
    isolation=st.checkbox(tr("AI-free task initiation"))
    st.subheader(tr("Behavioral indicators (1–5)"))
    prompt=st.slider(tr("Iterative prompt complexity"),1,5,3)
    fact=st.slider(tr("Independent fact checking"),1,5,3)
    mod=st.slider(tr("Manual editing of AI content"),1,5,3)
    blank=st.slider(tr("Difficulty starting without AI"),1,5,3)
    outage=st.slider(tr("Anxiety during AI outages"),1,5,3)
    atrophy=st.slider(tr("Perceived skill decline"),1,5,3)
    night=st.slider(tr("Late-night AI reliance"),1,5,3)
record={'Age':age,'Academic_Level':level,'Discipline':discipline,'Weekly_GenAI_Hours':hours,'Task_Brainstorming':int(brainstorm),'Task_Drafting':int(drafting),'Task_Coding':int(coding),'Quota_Enforced':int(quota),'Cognitive_Isolation_Mode':int(isolation),'Prompt_Complexity':prompt,'Fact_Check_Freq':fact,'Content_Mod_Rate':mod,'Blank_Page_Paralysis':blank,'System_Outage_Anxiety':outage,'Skill_Atrophy_Sense':atrophy,'Late_Night_Dependency':night}
try:
    X=encode_survey(record)
    st.session_state['assessment_v3']=record
except SurveyValidationError as exc:
    st.error("Survey validation error: "+str(exc))
    st.stop()
try:
    model,report=model_and_report()
except Exception as exc:
    st.error("Model initialization failed: "+str(exc))
    st.stop()
probs=model.predict_proba(X)[0]
score=balance_score(probs)
labels=['Healthy augmentation','Moderate reliance','High dependency pattern']
class_id=int(np.argmax(probs))
st.session_state["result_v3"]={"score":float(score),"probabilities":probs.tolist()}
metrics=st.columns(3)
metrics[0].metric(tr("AI Balance Score"),f"{score}/100")
metrics[1].metric(tr("Predicted cohort"),labels[class_id])
metrics[2].metric(tr("High-reliance probability"),f"{probs[2]*100:.1f}%")
st.progress(int(score))
st.subheader("Model cohort probabilities")
st.bar_chart(pd.DataFrame({'Probability':probs},index=labels))
st.subheader("Explainable AI · SHAP")
try:
    top=top_contributions(model,X,class_id,limit=10)
    fig=plot_contributions(top)
    st.pyplot(fig,use_container_width=True)
    import matplotlib.pyplot as plt
    plt.close(fig)
    st.caption("Model attribution, not causal evidence.")
except Exception as exc:
    st.warning("SHAP visualization unavailable: "+type(exc).__name__)
st.subheader("Personalized self-regulation coaching")
drivers=[]
if blank>=4: drivers.append("difficulty initiating independent work")
if night>=4: drivers.append("late-night AI reliance")
if fact<=2: drivers.append("limited fact checking")
if mod<=2: drivers.append("limited editing of AI output")
if hours>=15: drivers.append("high weekly AI use")
if not drivers: drivers=["maintaining independent reasoning"]
fallback="1. Start with a 15-minute independent outline before opening AI tools.\n\n2. Verify AI claims using independent primary sources.\n\n3. Set an AI usage window and review habits weekly."
if st.button("Generate coaching plan",type="primary"):
    key=os.getenv("ANTHROPIC_API_KEY")
    if not key:
        try: key=st.secrets.get("ANTHROPIC_API_KEY")
        except Exception: key=None
    if key:
        try:
            import anthropic
            response=anthropic.Anthropic(api_key=key).messages.create(model=os.getenv("ANTHROPIC_MODEL","claude-sonnet-4-5"),max_tokens=450,messages=[{"role":"user","content":f"Act as a supportive academic study coach. Provide exactly 3 practical nonjudgmental tips. The student's illustrative synthetic-model balance score is {score}/100. Concerns: {', '.join(drivers)}. Never diagnose addiction or claim clinical validity."}])
            st.write(response.content[0].text)
        except Exception:
            st.warning("Online coaching unavailable; showing offline guidance.")
            st.markdown(fallback)
    else: st.markdown(fallback)
with st.expander("Methods, evaluation and limitations"):
    st.write("K-Means K=3 pseudo-labels, XGBoost classification, TreeSHAP explanations, 400 synthetic profiles. Held-out accuracy measures reproduction of pseudo-labels, not validity on real students.")
    st.json(report)
