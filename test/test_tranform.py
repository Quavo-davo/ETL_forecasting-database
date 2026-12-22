from transform import clean_data
from extract import get_data 

def test_clean_data():
    sample_data = {
        "row_1": ["IT-NORD", "2026-12-22T22:00:00Z", "115.50"],
    }

    df = clean_data(sample_data)


    assert list(df.columns) == ["bidding_zone", "ts_utc", "price_eur_mwh"]
    assert df.loc["row_1", "bidding_zone"] == "IT-NORD"
    assert df.loc["row_1", "ts_utc"] == "2026-12-22T22:00:00Z"
    assert df.loc["row_1", "price_eur_mwh"] == 115.50
    assert df["price_eur_mwh"].dtype == "float64"
    assert df["bidding_zone"].dtype == "string"
