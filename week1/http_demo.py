import requests

# response = requests.get(
#     'https://httpbin.org/get',params={'subject':'瓦'},timeout=10
# )
response = requests.post(
    'https://httpbin.org/post',
    json={"subject":'编程',"min":60},timeout=10,
)
response.raise_for_status()
print('实际请求地址：', response.url)
print('响应状态码：', response.status_code)

data = response.json()
print('服务器收到的参数：', data['args'])
print('text', response.text)
print('data', data)
print('type(data)', type(data))

