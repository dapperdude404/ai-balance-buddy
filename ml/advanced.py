"""Nested synthetic pseudo-label benchmark; not external validation."""
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import f1_score
from ml.model_comparison import build_synthetic_benchmark
def benchmark(n=400, trials=5, seed=42):
    import optuna
    from lightgbm import LGBMClassifier
    from catboost import CatBoostClassifier
    X,y,meta=build_synthetic_benchmark(n,seed)
    results=[]
    for name in ("LightGBM","CatBoost"):
        def build(p):
            common=dict(n_estimators=p["trees"],learning_rate=p["rate"])
            if name=="LightGBM":
                return LGBMClassifier(**common,max_depth=p["depth"],random_state=seed,n_jobs=1,verbosity=-1)
            return CatBoostClassifier(iterations=p["trees"],learning_rate=p["rate"],depth=p["depth"],random_seed=seed,thread_count=1,verbose=False,allow_writing_files=False)
        scores=[]
        for a,b in StratifiedKFold(3,shuffle=True,random_state=seed).split(X,y):
            xa,ya=X.iloc[a],y[a]
            def objective(t):
                p=dict(trees=t.suggest_int("trees",30,100),rate=t.suggest_float("rate",.03,.2,log=True),depth=t.suggest_int("depth",3,6))
                return cross_val_score(build(p),xa,ya,cv=StratifiedKFold(2,shuffle=True,random_state=seed),scoring="f1_macro").mean()
            study=optuna.create_study(direction="maximize",sampler=optuna.samplers.TPESampler(seed=seed))
            study.optimize(objective,n_trials=trials)
            model=build(study.best_params).fit(xa,ya)
            scores.append(float(f1_score(y[b],model.predict(X.iloc[b]).ravel(),average="macro")))
        results.append(dict(model=name,macro_f1=sum(scores)/len(scores),outer_fold_scores=scores))
    return results,meta
