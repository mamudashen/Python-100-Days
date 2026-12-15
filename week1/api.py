from fastapi import FastAPI ,HTTPException ,Body
from pydantic import BaseModel ,Field , ConfigDict ,ValidationError
from datebase_tools import add_date,select_date,record_list , update_date,delete_date , total_sub ,total_date , total_date_week ,week_report,sentence_query
import os
from openai import OpenAI ,APIConnectionError
from typing import Literal
from fastapi.responses import HTMLResponse ,FileResponse
from pathlib import Path
import json
from RAG import retrieve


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

class SentenceRequest(BaseModel):
    sentence : str

class ExtractedRecord(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    subject: str = Field(min_length=1)
    min:int = Field(gt=0,strict=True)
@app.post('/api/record/sentence')
def add_sentencereport(record:SentenceRequest):
    fact = record.sentence.strip()
    if not fact:
        return {'status':'empty','report':'没有添加记录'}
    api_key = os.environ['DEEPSEEK_API_KEY']
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )
    try:
        response2 = client.responses.create(
            input=fact,
            instructions="""
                从学习描述中提取科目和分钟数，只输出合法 JSON，不加 Markdown 或解释。
                信息完整时输出例如：{"subject": "Python", "min": 30}。
                分钟数必须是大于 0 的整数。如果缺少科目或时长，只输出 Missing。
            """,
            model='deepseek-flash'
        )
        if response2.output_text.strip() == 'Missing':
            return {'status':'empty','report':'信息缺失'}
        else:
            date = json.loads(response2.output_text)
            record = ExtractedRecord.model_validate(date)
            return {'status':'success','report':record}
    except (APIConnectionError,json.JSONDecodeError, ValidationError) :
        return {'status':'outtime','report':f"暂时无法提取学习记录"}

class Query_record(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    day_begin : int = Field(ge=0,strict=True)
    day_end : int = Field(ge=0,strict=True)
    subject : str = Field(min_length=1)
    time : str = Field(min_length=1)


@app.post('/api/record/sentence_query')
def Time_query(time_record : SentenceRequest):
    fact = time_record.sentence.strip()
    if not fact:
        return {'status':'empty','report':'请重新输入'}
    api_key = os.environ['DEEPSEEK_API_KEY']
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )
    try:
        response3 = client.responses.create(
            input = fact,
            instructions="""
                从描述中提取时间段，即开始时间距离今天的推迟日期和结束时间距离今天的推迟日期以及科目，只输出合法 JSON，不加 Markdown 或解释。
                信息完整时输出例如：{"time":"距今三天内","day_begin": 6, "day_end": 0,"subject":Python}。
                结束时间为今天则day_end为0，一周则day_begin为6，即算往前推多少天，必须是不小于 0 的整数。如果缺少科目或时间范围，只输出 Missing。
                        """,
            model='deepseek-flash'
        )
        if response3.output_text.strip() == 'Missing':
            return {'status':'empty','report':'信息缺失'}
        else:
            date = json.loads(response3.output_text)
            query_record = Query_record.model_validate(date)

            return {"status":"success","report" : query_record }
    except (APIConnectionError,json.JSONDecodeError, ValidationError) :
        return {'status':'outtime','report':f"暂时无法提取学习记录"}

@app.post('/api/record/sentence_query/post_record')
def SQL_query(record:Query_record):
    return sentence_query('record',record.day_begin,record.day_end,record.subject)



        
    
@app.get('/')
def home():
    return FileResponse(address,media_type="text/html")



@app.post("/api/ask")
def rag(question : str = Body(embed=True)):
    answer , rag = retrieve(question.strip())
    return answer ,rag
