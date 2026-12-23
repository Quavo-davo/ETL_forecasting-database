from extract import get_data
from transform import clean_data
from load import table_maker

first = '2024-01-01'
last = '2026-12-12'
region = 'IT-North'

ones = get_data(region,first,last)
twos = clean_data(ones)
threes = table_maker(twos) 
