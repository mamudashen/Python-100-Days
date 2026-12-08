from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel ,Field
from datebase_tools import add_date,select_date,record_list , update_date,delete_date , total_sub ,total_date , total_date_week ,week_report
import os
from openai import OpenAI ,APIConnectionError
from typing import Literal
from fastapi.responses import HTMLResponse ,FileResponse
from pathlib import Path

address = Path(__file__).resolve().parent / "home.html"


app = FastAPI()

class Recordcreat(BaseModel):
    subject:str = Field(min_length=1)
    min:int = Field(gt=0)
class Minstyle(BaseModel):
    min:int = Field(gt=0)
class Totle_day(BaseModel):
    day:str

@app.get('/api/record')
def get_record_list(subject:str | None = None):
    cursors = record_list('record',query_subject=subject)
    
    return cursors
@app.post('/api/record')
def post_record(record:Recordcreat):
    id = add_date('record',record.subject,record.min)
    return {
        'message':'新增记录',
        'record':record,
        'id':id
    }


@app.get('/api/record/{id}')
def get_reord(id:int):
    rows = select_date('record',id,'id','subject','min','day')
    if not rows:
        raise HTTPException(status_code=404 ,detail='记录不存在')
    else:
        return rows[0]

@app.patch('/api/record/{id}')
def re_min(id,record:Minstyle):
    count = update_date('record',id,'min',record.min)
    if count == 0:
        raise ValueError('没有相关记录')
    else:
        return {f"id:{id},min:{record.min}"}

@app.delete('/api/record/{id}')
def delete_record(id:int):
    count = delete_date('record',id)
    if count == 0:
        raise ValueError('没有对应记录')
    else:
        print(f'已经删除id为{id}的记录')
        return f"一共删除{count}条记录"

@app.get('/api/record/stats/by-subject')
def total_subject():
    return total_sub('record')

@app.get('/api/record/stats/by-day')
def total_day_c(query_day:str | None = None):
    return total_date('record',query_day=query_day)

@app.get('/api/record/stats/by-day/week')
def total_day_week():
    return total_date_week('record')

class Response_API(BaseModel):
    status: Literal['success','outtime','empty']
    report: str 

@app.get('/api/record/week/report',response_model=Response_API)
def get_weekreport():
    fact = week_report('record')
    if fact == None:
        return {'status':'empty','report':'最近七天没有记录'}
    api_key = os.environ['DEEPSEEK_API_KEY']
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )
    try:
        response = client.responses.create(
            input=fact,
            instructions='根据提供的学习数据,写一个简短的中文学习周报,保留数字和日期,不编造信息,并给予一定的评价',
            model='deepseek-flash'
        )
        return {'status':'success','report':response.output_text}
    except APIConnectionError:
        return {'status':'outtime','report':f"暂时无法生成 AI 周报。以下是本周的学习统计：\n{fact}"}
    
@app.get('/')
def home():
    return FileResponse(address,media_type="text/html")