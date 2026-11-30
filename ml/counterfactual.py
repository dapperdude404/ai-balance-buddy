from itertools import product
from ml.what_if import simulate
def search(model,baseline,limit=5):
    """Bounded hypothetical search; no causal or behavioral guarantees."""
    results=[]
    for fact,edit,quota in product(range(int(baseline["Fact_Check_Freq"]),6),range(int(baseline["Content_Mod_Rate"]),6),[int(baseline["Quota_Enforced"]),1]):
        changes={k:v for k,v in {"Fact_Check_Freq":fact,"Content_Mod_Rate":edit,"Quota_Enforced":quota}.items() if v!=baseline[k]}
        if not changes: continue
        result=simulate(model,baseline,changes)
        if result["delta"]>0:
            results.append({**result,"changes":changes,"cost":sum(abs(v-baseline[k]) for k,v in changes.items())})
    return sorted(results,key=lambda r:(-r["delta"],r["cost"]))[:limit]
