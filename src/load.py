import pandas as pd 
import psycopg2
import os 
from dotenv import load_dotenv
from extract import get_data
load_dotenv()
from transform import clean_data

first = '2024-01-01'
last = '2026-12-12'
region = 'IT-North'

def table_maker():
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        dbname=os.getenv("POSTGRES_DB"),
    )
    reust = get_data(region,first,last)
    dattas = clean_data(reust)
    rows = list(dattas.itertuples(index=False, name=None))
    curr = conn.cursor()

    curr.execute(""" CREATE TABLE IF NOT EXISTS energy(
        bidding_zone TEXT NOT NULL,
        ts_utc TEXT NOT NULL,
        price_eur_mwh NUMERIC(10,2),
        PRIMARY KEY (bidding_zone,ts_utc)
        )
    """) 

    curr.execute(""" INSERT INTO energy (bidding_zone, ts_utc, price_eur_mwh) VALUES
    (%s,%s,%s)
    """, rows)

    conn.commit()
    curr.close()
    conn.close()

    
