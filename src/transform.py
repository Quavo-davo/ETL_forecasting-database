from extract import get_data
import pandas as pd 

def clean_data(data,region='IT-North'):
    clean = pd.DataFrame({'unix_seconds': data['unix_seconds'], 'price': data['price']})
    clean['ts_utc'] = pd.to_datetime(clean['unix_seconds'], unit='s', utc=True).dt.strftime('%Y-%m-%dT%H:%M:%SZ')
    clean['bidding_zone'] = region 
    clean = clean.drop(columns=['unix_seconds'])
    clean = clean.rename(columns={'price': 'price_eur_mwh'})
    clean = clean[['bidding_zone', 'ts_utc', 'price_eur_mwh']]
    return clean
