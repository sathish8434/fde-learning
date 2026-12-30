from types import NoneType

import requests

r = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)
print(r.status_code)        # 200

user = r.json()             # JSON → Python dict
print(user["name"])                 # Leanne Graham
print(user["address"]["city"])      # Gwenborough  (a dict inside a dict)

r = requests.get("https://jsonplaceholder.typicode.com/posts",
                 params={"userId": 1}, timeout=10)
print(r.url)          # .../posts?userId=1
posts = r.json()      # a list of dicts
print(len(posts))     # 10
for p in posts[:3]:
    print(p["id"], p["title"])


nums = [10, 20, 30, 40, 50]

nums[:3]    # [10, 20, 30]   first 3 items
nums[1:3]   # [20, 30]       from position 1 up to (not including) 3
nums[2:]    # [30, 40, 50]   from position 2 to the end
nums[-2:]   # [40, 50]       the last 2 items

r = requests.get("https://jsonplaceholder.typicode.com/users/999", timeout=10)
print(r.status_code)  # 404

if r.status_code == 200:
    print(r.json()["name"])
else:
    print("Not found:", r.status_code)


new_post = {"title": "Test", "body": "Hello", "userId": 1}
r = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post, timeout=10)
print(r.status_code)  # 201
print(r.json())       # {'title': 'Test', 'body': 'Hello', 'userId': 1, 'id': 101}



try:
    r = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)
except requests.exceptions.RequestException as e:
    print("Network problem:", e)          # no answer: no internet, timeout...
else:
    if r.status_code == 200:
        print(r.json()["name"])
    else:
        print("API error:", r.status_code) # answer, but an error code

r = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
print(r.status_code)        # 200

users = r.json()             # JSON → Python dict
for user in users:
    print(user["name"], user["email"])

for user in users:
    if user["address"]["city"].startswith("S"):
        print(user["name"], user["address"]["city"])
    

r = requests.get("https://api.frankfurter.app/latest",
                 params={"from": "USD", "to": "INR,EUR"}, timeout=10)
if r.status_code == 200:
    currency_data = r.json()
else:
    currency_data = None

if currency_data is not None:
    rate = currency_data["rates"]["INR"]
    print(f"1 USD = {rate} INR")
    print(f"1200 USD = {1200 * rate} INR")
else:
    print("Could not get rates")


def get_user(user_id):
    
    try:
        r = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}", timeout=10)
    except requests.exceptions.RequestException as e:
        print("Network problem:", e)    
        return None      # no answer: no internet, timeout...
    else:
        return r.json() if r.status_code == 200 else None


res = get_user(1)   # {'id': 1, 'name': 'Leanne Graham', ...}
print(res["name"],res["id"])   # Leanne Graham

res = get_user(999) # None
print(res)          # None

r = requests.get("https://jsonplaceholder.typicode.com/comments",
                 params={"postId": 1, "id": 3}, timeout=10)
print(r.url)    # .../comments?postId=1&id=3
print(r.json())

r = requests.get("https://jsonplaceholder.typicode.com/users",
                 params={"id": [1, 2, 3]}, timeout=10)
print(r.url)    # .../users?id=1&id=2&id=3

params = {
    "from": "USD",
    "to": "INR,EUR",
}
r = requests.get("https://api.frankfurter.app/latest", params=params, timeout=10)