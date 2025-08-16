import requests

endpoint = "http://127.0.0.1:8000/api/products/12/update/"

data = {
    "title": "title of id 12 is changed with no content",
}

res = requests.put(endpoint, json=data)
print(res.json())
