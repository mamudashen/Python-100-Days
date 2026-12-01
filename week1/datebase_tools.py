import sqlite3
from pathlib import Path
from datetime import date

db_path = Path(__file__).parent.resolve() /'data' / 'record.db'

def record_list(table ,db_path=db_path):
    sql = f" SELECT * FROM {table} "
    conn = sqlite3.connect(db_path)
    try: 
        cursos = conn.execute(
            sql,
        )
        for i in cursos.fetchall():
            print(i)
        return cursos.fetchall()
    finally:
        conn.close()

def add_date(table ,subject , min ,db_path=db_path):
    conn = sqlite3.connect(db_path)
    sql = f"INSERT into {table} (subject , min ,day) VALUES (?,?,?)"
    day = date.today().isoformat()
    try:
        conn.execute(
            sql,(subject,min,day)
        )
        conn.commit()
    finally:
        conn.close()

def select_date(table ,id,*args,db_path=db_path):
    tup = args
    colmn = ','.join(tup)
    sql = f" SELECT {colmn} FROM {table} WHERE id = ?"
    conn = sqlite3.connect(db_path)
    try: 
        cursos = conn.execute(
            sql,(int(id),)
        )

        return cursos.fetchall()
    finally:
        conn.close()

def update_date(table ,id,clomn,value,db_path=db_path):
    sql = f" UPDATE {table} SET {clomn} = ? WHERE id = ?"
    conn = sqlite3.connect(db_path)
    try:    
        conn.execute(
            sql,(value,int(id))
        )
        conn.commit()
    finally:
        conn.close()

def delete_date(table ,id,db_path=db_path):
    sql = f" DELETE FROM {table} WHERE id = ?"
    conn = sqlite3.connect(db_path)
    try: 
        
        conn.execute(
            sql,(int(id),)
        )
        conn.commit()
        
    finally:
        conn.close()

