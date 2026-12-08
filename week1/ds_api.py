
from openai import OpenAI
import os
import requests
url = 'http://127.0.0.1:8000/api/record'
import requests
# response = requests.get(url+f'/stats/by-day/week')
# response.raise_for_status()
# rows = response.json()
# sum_time = sum([row[0] for row in rows])
# sum_days = len(rows)
# best_min , best_day,_ = max(rows , key= lambda ro: ro[0])
# for row in rows:
#     print(f"day:{row[1]},total_minutes:{row[0]},record_count:{row[2]}")

# fact = f"总计学习时间为：{sum_time}；一共学习天数为：{sum_days}；其中学习最长的一天为：{best_day}，该天共学习{best_min}分钟。"

# deepseek_api = os.environ['DEEPSEEK_API_KEY']

# client = OpenAI(
#     api_key=deepseek_api,
#     base_url="https://api.deepseek.com",
# )

# response = client.responses.create(
#     model='deepseek-flash',
#     instructions='根据提供的学习数据,写一个简短的中文学习周报,保留数字和日期,不编造信息',
#     input=fact
# )

response = requests.get(url+'/week/report') 
response.raise_for_status()
response = response.json()
print(response['status'])
print(response['report'])
