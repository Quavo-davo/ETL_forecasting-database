from extract import get_data
from transform import table_maker

def test_table_maker(monkeypatch):
    monkeypatch.setattr(psycopg2, "connect", )
