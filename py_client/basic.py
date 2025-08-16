import requests


# endpoint = "https://httpbin.org/anything"
endpoint = "http://127.0.0.1:8000/api/"
# res = requests.get(endpoint)
# print(res.text)
# print(res.status_code)



res = requests.post(endpoint, json={"title": "abc123", "content": "hello world", "price":"9999"}) # Http request
print(res.json())        # python dict (requests auto-converted it) ==> single quotes ''
# print(res.text)          # json string (Django server sent it....raw data) ==> double quotes ""
# print(res.headers)




