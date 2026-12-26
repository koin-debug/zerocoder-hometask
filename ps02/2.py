import requests

url = 'https://jsonplaceholder.typicode.com/posts'
headers = {'User-Agent': 'zerocoder-learning-script'}
params = {'userId': 1}


response = requests.get(url, headers=headers, params=params, timeout=10)

print(response.status_code)
print(response.url)
print(response.headers)
print(response.text)