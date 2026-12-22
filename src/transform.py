from extract import get_data
import pandas as pd 

def clean_data(data):
    clean = pd.DataFrame.from_dict(
            data,orient='index',columns = ['bidding_zone', 'ts_utc', 'price_eur_mwh']).astype({'bidding_zone': 'string', 'ts_utc': 'string', 'price_eur_mwh': float})
    return clean
