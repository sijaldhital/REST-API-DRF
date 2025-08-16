import requests
from getpass import getpass


# To get a token from the server after entering username and password
auth_endpoint = "http://127.0.0.1:8000/api/auth/"
username = input("Enter your username: \n")
password = getpass("Enter your password: \n")


auth_res = requests.post(auth_endpoint, json={'username': username, 'password': password})
print(auth_res.json())



# To get a list of products... calling the API
if auth_res.status_code == 200:
    token = auth_res.json()['token']
    headers = {
        "Authorization": f"Bearer {token}"
    }
    endpoint = "http://127.0.0.1:8000/api/products/"


    res = requests.get(endpoint, headers=headers)
    data = res.json()
    next_url = data['next']
    results = data['results']
    print("next_url", next_url)
    print(results)

    
    # if next_url is not None:                                           # check and fetch the next page
    #      res = requests.get(next_url, headers=headers)


    # print(res.json())
