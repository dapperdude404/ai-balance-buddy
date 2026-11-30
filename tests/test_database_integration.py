import os
from pathlib import Path
import pytest
from storage_v3 import connect,save,history,delete_history
def test_database_isolation():
    dsn=os.getenv("TEST_DATABASE_URL")
    if not dsn: pytest.skip("Dedicated integration database required")
    with connect(dsn) as conn:
        conn.execute(Path("db/001_assessments.sql").read_text())
        delete_history(conn,"test-a")
        delete_history(conn,"test-b")
        save(conn,"test-a",70,[.6,.3,.1],True)
        assert len(history(conn,"test-a"))==1
        assert history(conn,"test-b")==[]
        assert delete_history(conn,"test-b")==0
        assert delete_history(conn,"test-a")==1
        assert history(conn,"test-a")==[]
