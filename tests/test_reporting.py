from ml.reporting import assessment_pdf,synthetic_csv
import pandas as pd
import io
def test_pdf():
    assert assessment_pdf(70,[.6,.3,.1]).startswith(b"%PDF")
def test_csv():
    df=pd.read_csv(io.BytesIO(synthetic_csv(10)))
    assert len(df)==10 and set(df.data_origin)=={"synthetic"}
