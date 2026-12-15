import sqlite3
from pathlib import Path
from datetime import date , timedelta

db_path = Path(__file__).parent.resolve() /'data' / 'record.db'

def record_list(table ,db_path=db_path,query_subject = None):
    sql1 = f" SELECT * FROM {table} "
    sql2 = f" SELECT * FROM {table} WHERE subject = ?"
    conn = sqlite3.connect(db_path)
    try: 
        if query_subject == None:
            cursos = conn.execute(
                sql1,
            )
        else:
            cursos = conn.execute(sql2,(query_subject,))
        return cursos.fetchall()
    finally:
        conn.close()

def add_date(table ,subject , min ,db_path=db_path):
    conn = sqlite3.connect(db_path)
    sql = f"INSERT into {table} (subject , min ,day) VALUES (?,?,?)"
    day = date.today().isoformat()
    try:
        cursor = conn.execute(
            sql,(subject,min,day)
        )
        conn.commit()
        return cursor.lastrowid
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
        cursors = conn.execute(
            sql,(value,int(id))
        )
        conn.commit()
        return cursors.rowcount

    finally:
        conn.close()

def delete_date(table ,id,db_path=db_path):
    sql = f" DELETE FROM {table} WHERE id = ?"
    conn = sqlite3.connect(db_path)
    try: 
        
        cursors = conn.execute(
            sql,(int(id),)
        )
        conn.commit()
        return cursors.rowcount
        
    finally:
        conn.close()

def total_sub(table,db_path=db_path):
    sql = f"SELECT subject ,SUM(min) AS total_min ,COUNT(*) FROM {table} GROUP BY subject"
    conn = sqlite3.connect(db_path)
    try:
        cursors = conn.execute(sql).fetchall()
        conn.commit()
        return cursors
    finally:
        conn.close()  

def total_date(table,query_day=None,db_path=db_path):
    sql = f"SELECT SUM(min) AS total_min , day ,COUNT(*) FROM {table} GROUP BY day"
    params = ()
    if query_day is not None:
        sql = f'SELECT SUM(min) AS total_min , day ,COUNT(*) FROM {table} WHERE day = ? GROUP BY day'
        params = (query_day,)
    
    conn = sqlite3.connect(db_path)
    try:
        cursors = conn.execute(sql,params)
        return cursors.fetchall()
    finally:
        conn.close()

def total_date_week(table,db_path=db_path):
    end = date.today()
    start = end - timedelta(days=6)

    sql = f"SELECT SUM(min) AS total_min , day ,COUNT(*) FROM {table} WHERE day BETWEEN ? and ? GROUP BY day ORDER BY day"
    params = (start.isoformat(),end.isoformat())
    
    conn = sqlite3.connect(db_path)
    try:
        cursors = conn.execute(sql,params)
        return cursors.fetchall()
    finally:
        conn.close()

def week_report(table,db_path = db_path):
    rows = total_date_week(table,db_path=db_path)
    if rows is None:
        return None
    sum_time = sum([row[0] for row in rows])
    sum_days = len(rows)
    best_min , best_day,_ = max(rows , key= lambda ro: ro[0])
    fact = f"总计学习时间为：{sum_time}；一共学习天数为：{sum_days}；其中学习最长的一天为：{best_day}，该天共学习{best_min}分钟。"
    return fact

def sentence_query(table,day_begin,day_end,subject,db_path=db_path):
    today = date.today()
    end = today - timedelta(days=day_end)
    begin = today - timedelta(days=day_begin)
    sql = f"SELECT SUM(min) AS time_total ,COUNT(*) FROM {table} WHERE day BETWEEN ? and ? AND subject = ?"
    conn = sqlite3.connect(db_path)
    try:
        cursors = conn.execute(sql,(begin.isoformat(),end.isoformat(),subject))
        return cursors.fetchall()
    finally:
        conn.close()

