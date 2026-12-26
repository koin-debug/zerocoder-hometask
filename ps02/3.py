import requests

url = 'https://jsonplaceholder.typicode.com/posts'
headers = {'User-Agent': 'zerocoder-learning-script'}
params = {
    'title': 'foo',
    'body': 'bar',
    'userId': 1
    }


response = requests.post(url, headers=headers, json=params, timeout=10)

print(response.status_code)
print(response.headers)
print(response.json())