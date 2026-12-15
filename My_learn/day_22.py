import requests
from PIL import Image
from io import BytesIO
url = 'https://dog.ceo/api/breeds/image/random'
response = requests.get(url,timeout=10)
response.raise_for_status()#检查 HTTP 请求是否成功；如果服务器返回错误状态码，就主动抛出异常。
re = response.json()
print(re)

img_url = re['message']
img_re = requests.get(img_url)

image = Image.open(BytesIO(img_re.content))

Image._show(image)