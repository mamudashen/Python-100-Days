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

    facts = '最近 7 天累计学习 90 分钟。'
    expected = "本周累计学习 90 分钟，继续保持！"

    monkeypatch.setattr(api,"week_report",lambda table :facts)
    def fake_talk(fake_query):
        assert fake_query == facts
        return expected
    url = 'http://127.0.0.1:8000/api/record'

    response = client.get('/api/record/week/record').json()
    ex = fake_talk(response)
    assert ex == expected


