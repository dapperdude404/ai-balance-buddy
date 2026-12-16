from ml.advanced import benchmark
def test_advanced_smoke():
    rows,meta=benchmark(n=90,trials=1)
    assert {r["model"] for r in rows}=={"LightGBM","CatBoost"}
    assert all(0<=r["macro_f1"]<=1 for r in rows)
