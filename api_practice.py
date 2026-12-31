import requests

data = requests.get('https://jsonplaceholder.typicode.com/posts')
print(data.status_code)
print(data.json())

for post in data.json():
  print(f"post id: {post['id']},title : {post['title']}")

data = requests.post('https://jsonplaceholder.typicode.com/posts',json={
  'title':'wow',
  'body': 'nice',
  'user_id':2
})
print(data.status_code)
print(data.json())

import requests

url = "https://api.example.com/data"

headers = {
    "Authorization": "Bearer YOUR_API_KEY"
}

response = requests.get(url, headers=headers)

print(response.status_code)