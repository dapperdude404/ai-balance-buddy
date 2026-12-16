from survey_schema import encode_survey
from features import balance_score

MUTABLE={"Weekly_GenAI_Hours","Fact_Check_Freq","Content_Mod_Rate","Blank_Page_Paralysis","Quota_Enforced","Cognitive_Isolation_Mode"}
def simulate(model, baseline, changes):
    if set(changes)-MUTABLE:
        raise ValueError("Only actionable survey fields may change")
    alternative={**baseline,**changes}
    before=balance_score(model.predict_proba(encode_survey(baseline))[0])
    after=balance_score(model.predict_proba(encode_survey(alternative))[0])
    return {"before":before,"after":after,"delta":round(after-before,1)}
