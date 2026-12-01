from week1.datebase_tools import add_date ,select_date , update_date ,delete_date
import sqlite3
from pathlib import Path

def test_datebase(tmp_path):
    file = Path(tmp_path).resolve()/'record.db'
    conn = sqlite3.connect(file)
    conn.execute(
        '''
        CREATE TABLE IF NOT EXISTS record(
        id INTEGER PRIMARY KEY,
        subject TEXT NOT NULL,
        min INTEGER NOT NULL CHECK (min > 0),
        day TEXT NOT NULL
        )
'''
    )
    conn.commit()
    add_date('record','编程',60,file)
    time = select_date('record',1,"min",db_path=file)[0][0]
    assert time == 60
    update_date('record',1,"min",40,file)
    time = select_date('record',1,"min",db_path=file)[0][0]
    assert time == 40
    delete_date('record',1,file)
    assert select_date('record',1,"min",db_path=file) == []




