from fastapi.testclient import TestClient
from pathlib import Path
import sqlite3
import api
from functools import partial

def test_api(tmp_path,monkeypatch):
    file = tmp_path/'test.db'
    conn = sqlite3.connect(file)
    conn.execute(
        '''CREATE TABLE IF NOT EXISTS record (
        id INTEGER PRIMARY KEY,
        subject TEXT NOT NULL,
        min INTEGER NOT NULL CHECK (min > 0),
        day TEXT NOT NULL)'''
    )
    conn.commit()

    client = TestClient(api.app)
    for name in {'add_date','select_date','update_date','delete_date'}:
        original = getattr(api,name)
        test_original = partial(original,db_path = file)
        monkeypatch.setattr(api,name,test_original)

    url = 'http://127.0.0.1:8000/api/record'

    change_id = client.post(url,json={'subject':"program",'min':150}).json()['id']
    mins = client.get(url+f'/{change_id}').json()[2]
    assert mins == 150
    response = client.patch(f'/api/record/{change_id}',json={'min':0})
    assert response.status_code == 422
    assert response.json()['detail'][0]['loc'] == ['body', 'min']
    client.delete(url+f'/{change_id}')
    assert client.get(url+f'/{change_id}').status_code == 404

