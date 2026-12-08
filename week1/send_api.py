import requests
url = 'http://127.0.0.1:8000/api/record'
# subject = input('学习科目：').strip()
# min = int(input('学习时间').strip())

# record = {
#     'subject':subject,
#     'min':min
# }
# query_subject = input('请输入查询科目').strip()
# params = {'subject':query_subject} if query_subject else None
# response_list = requests.get(url,params=params).json()
# for rows in response_list:
#     print(rows)


# response = requests.post(url,json=record,timeout=10)
# response.raise_for_status()
# print('已保存。')

# record_id = response.json()['id']
# respon2 = requests.get(url+f'/{record_id}')
# respon2.raise_for_status()
# res = respon2.json()
# print(res)

# id = int(input('请输入查询id').strip())
# min = int(input('请输入更新的时间').strip())
# response3 = requests.patch(url+f'/{id}',json={'min':min} ,timeout=10).json()
# print(response3)

# id = int(input('请输入删除id').strip())
# count = requests.delete(url+f"/{id}")

# response = requests.get(url+'/stats/by-subject').json()
# for row in response:
#     print(f"subject:{row[0]},total_minutes:{row[1]},record_count:{row[2]}")
# query_day = input('请输入查询日期').strip()
# params = {'day':query_day} if query_day else None
# response = requests.get(url+f'/stats/by-day',params=params)
# response.raise_for_status()
# rows = response.json()
# for row in rows:
#     print(f"day:{row[1]},total_minutes:{row[0]},record_count:{row[2]}")


response = requests.get(url+f'/stats/by-day/week')
response.raise_for_status()
rows = response.json()
sum_time = sum([row[0] for row in rows])
sum_days = len(rows)
best_min , best_day,_ = max(rows , key= lambda ro: ro[0])
for row in rows:
    print(f"day:{row[1]},total_minutes:{row[0]},record_count:{row[2]}")

print(f"总计学习时间为：{sum_time}；一共学习天数为：{sum_days}；其中学习最长的一天为：{best_day}，该天共学习{best_min}分钟。")