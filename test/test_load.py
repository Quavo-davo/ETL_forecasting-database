from unittest.mock import MagicMock
import load 
from load import table_maker

def test_table_maker(monkeypatch):
    mock_conn = MagicMock()
    mock_cursor mock_conn.cursor.return_value

    monkeypatch.setattr(load.psycopg2, 'connect', lambda **kwargs: mock_conn)
    monkeypatch.setattr(load, 'get_data', lambda region, first, last:{
        'row_1': ['IT-North', '2024-01-01T00:00:00Z', '115.50']
        })

    table_maker()

    calls = mock_cursor.excute/call_args_list
    sql = [c.args[0] for c in calls]

    assert any('CREATE TABLE' in s for s in sql)
    assert any('INSERT INTO' in s for s in sql)

    insert_call = [c for c in calls if 'INSERT INTO' in c.args[0]][0]
    assert insert_call.args[1] == [('IT-North', '2024-01-01T00:00:00Z', 115.5)]

    mock_conn.commit.assert_called_once()
    
