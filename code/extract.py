import pandas as pd 
import requests
import os 
import time 

def get_data(first,last):
    import requests
    r = requests.get(
        "https://api.energy-charts.info/price",
        params={"bzn": "IT-North", "start": first, "end": last},
    )
    return r
