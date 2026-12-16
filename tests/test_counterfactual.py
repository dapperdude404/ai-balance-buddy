from ml.counterfactual import search
from train import train,generate
def test_search():
    model,_=train(save=False)
    row=generate(n=1).iloc[0].to_dict()
    results=search(model,row,limit=3)
    assert len(results)<=3
    assert all(r["delta"]>0 and r["cost"]>0 for r in results)
