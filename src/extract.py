import pandas as pd 
import requests
import os 
import time 

def get_data(region,first,last):
    r = requests.get(
        "https://api.energy-charts.info/price",
        params={"bzn": region, "start": first, "end": last},

    )
    data= r.json()
    return data 
