import pytest
from train import generate,train
from ml.what_if import simulate
def test_simulation():
    model,_=train(save=False)
    row=generate(n=1).iloc[0].to_dict()
    result=simulate(model,row,{})
    assert result["delta"]==0
    with pytest.raises(ValueError):
        simulate(model,row,{"Age":30})
