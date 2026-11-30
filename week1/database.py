import sqlite3
from pathlib import Path
from datetime import date

db_path = Path(__file__).parent.resolve() /'data' / 'record.db'
db_path.parent.mkdir(parents=True , exist_ok= True)
conn = sqlite3.connect(db_path)
conn.execute(
                """
            CREATE TABLE IF NOT EXISTS record(
            id INTEGER PRIMARY KEY,
            subject TEXT NOT NULL,
            min INTEGER NOT NULL CHECK (min > 0),
            day TEXT NOT NULL 
            )
            """
            )
# conn.execute(
#     'INSERT INTO record (subject , min ,day) VALUES (?,?,?)',('抖音',120,date.today().isoformat())
# )

conn.commit()

curos = conn.execute(
    'SELECT id ,subject , min ,day FROM record ORDER BY id ASC'
)

for _ in curos.fetchall():
    print(_)
delete_id = [(2,),(4,),(5,),(6,),(7,)]
conn.executemany(
    'DELETE FROM record WHERE id = ?',delete_id
)

conn.commit()
# cursors = conn.execute(
#     "SELECT id ,subject , min ,day FROM record WHERE day = ? ORDER BY day ASC, id ASC",(date.today().isoformat(),)
# )

# cursors = conn.execute(
#     "SELECT subject , SUM(min) , COUNT(*) FROM record WHERE day = ? GROUP BY subject ORDER BY subject ASC",(date.today().isoformat(),)
# )

# rows = cursors.fetchall()

# for i in rows:
#     print(i)

conn.close()