import sqlite3
from pathlib import Path
from datetime import date
from datebase_tools import record_list , select_date , add_date , update_date ,delete_date

db_path = Path(__file__).parent.resolve() /'data' / 'record.db'


def main():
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
    conn.commit()
    conn.close()

    while True:
        ans = input('请输入所要进行的功能： 0 查看所有记录; 1 增加记录； 2 查询记录； 3 更新记录； 4 删除记录； 5 退出。')  
        match ans:
            case '0': record_list('record')
            case '1': 
                subject = input('请输入科目')
                min = int(input('请输入学习时间'))
                if not subject:
                    raise ValueError('科目不能为空')
                if not min or min <= 0 :
                    raise ValueError('学习时间不能为空或者小于0')
                add_date('record',subject,min)
            case '2': 
                id = int(input('请输入查询id'))
                texts = input('请输入查询列名，用英文逗号，分隔')
                columns = [items.strip() for items in texts.split(',')]
                cru = select_date('record',id,*columns)
                print(cru[0])
            case '3': 
                id = int(input('请输入修改id'))
                column = input('请输入修改的列名')
                value = input('请输入新值')
                if column == 'min' :
                    value = int(value)
                update_date('record',id,column,value)
            case '4': 
                id = int(input('请输入删除id'))
                ans = input('确认删除吗?确认按y').strip().lower()
                if ans == 'y':
                    delete_date('record',id)
                    print(f'已删除id为{id}的记录')
            case '5': 
                break
            case _: 
                print('无效指令')


if __name__ == '__main__':
    main()

