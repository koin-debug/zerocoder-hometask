import requests

url = 'https://api.github.com'
headers = {'User-Agent': 'zerocoder-learning-script'}

response = requests.get(url, headers=headers, timeout=10)
print(response.status_code)

if response.ok:
    print(response.json())
else:
    print("Произошла ошибка:", response.status_code)
    print("Текст ошибки:", response.text)
