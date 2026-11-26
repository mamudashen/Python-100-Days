import json
from pathlib import Path
import pandas as pd
def save_record(record , filename='data/records.json'):
    path = Path(filename)
    path.parent.mkdir(parents=True,exist_ok=True)#path.parent -> data,如果不存在就创建它
    with open(path,'w',encoding="utf-8") as file :
        json.dump(record,file,ensure_ascii=False,indent=2)

        r'''
        json.dump(
    records,             # 要序列化的 Python 对象
    file,                # 写入的文件对象
    ensure_ascii=False,  # 中文直接保存，不转换成 \uXXXX
    indent=2             # 使用两个空格缩进，美化格式
)'''


def load_record(filename='data/records.json'):
    path = Path(filename)
    if not path.exists():
        return []

    with open(path,'r',encoding='utf-8') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError as error:
            print(f"加载的不是JSON格式文件")
            raise

def to_csv(record , filename='data/records.csv'):
    df = pd.DataFrame(record)
    df.to_csv(filename,index=False,encoding='utf-8')


        