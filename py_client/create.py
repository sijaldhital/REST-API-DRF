import requests

headers = {
     'Authorization': 'Bearer 49e818bef91f3a8b8183d613cb6c3f7a4ea6b324'
    }
endpoint = "http://127.0.0.1:8000/api/products/"

data = {
    "title": "token and stuff",
    "price": "4444",
}

res = requests.post(endpoint, json=data, headers=headers)
print(res.json())
