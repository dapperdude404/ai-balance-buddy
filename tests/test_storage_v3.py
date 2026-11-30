from unittest.mock import MagicMock
import pytest
from storage_v3 import identity_key,save,history,delete_history
def test_identity():
    assert identity_key("issuer","a")!=identity_key("issuer","b")
    with pytest.raises(ValueError): identity_key("", "a")
def test_consent():
    conn=MagicMock()
    with pytest.raises(ValueError): save(conn,"owner",50,[.3,.4,.3],False)
    conn.cursor.assert_not_called()
def test_owner_scope():
    conn=MagicMock()
    history(conn,"a")
    cur=conn.cursor.return_value.__enter__.return_value
    assert cur.execute.call_args.args[1]==("a",)
    delete_history(conn,"b")
    assert cur.execute.call_args.args[1]==("b",)
