from extract import get_data
import pytest 


first = '2024-01-01'
last = '2026-12-12'
region = 'IT-North'
def test_get_data():
    result = get_data(region,first,last)
    
    assert result != None, 'No data found'
    assert isinstance(result,dict), 'Not a Dictonary'
    assert bool(result), "It's Empty" 
    print(result.keys())
