import requests

url = 'https://api.github.com/search/repositories'
headers = {'User-Agent': 'zerocoder-learning-script'}
params = {'q': 'language: html', 'sort': 'stars', 'order': 'desc'}

response = requests.get(url, headers=headers, params=params, timeout=10)
print(response.status_code)

if response.ok:
    print(response.json())
else:
    print("Произошла ошибка:", response.status_code)
    print("Текст ошибки:", response.text)
