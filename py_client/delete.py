import requests

product_id = input("What product id do you want to delete? \n")
try:
    product_id = int(product_id)
except:
    product_id = None
    print(f"{product_id} is not a valid id.")

if product_id:
    endpoint = f"http://127.0.0.1:8000/api/products/{product_id}/delete/"
res = requests.delete(endpoint)
print(res.status_code, res.status_code==204)
