import os
from dotenv import load_dotenv
import requests

load_dotenv()                    # reads .env into environment variables
key = os.getenv("API_KEY")

if key is None:
    print("API_KEY is missing. Add it to .env")
else:
    print("Key loaded")          # never print the key itself!


  

r = requests.get("https://httpbin.org/bearer", timeout=10)
print(r.status_code)             # 401  no key, not allowed

headers = {"Authorization": f"Bearer {key}"}
r = requests.get("https://httpbin.org/bearer", headers=headers, timeout=10)
print(r.status_code)             # 200
print(r.json())                  # {'authenticated': True, 'token': 'test-key-123'}





def call_secure_api():
    key = os.getenv("API_KEY")

    if key is None:
        print("API_KEY is missing. Add it to .env")
        return None

    headers = {"Authorization": f"Bearer {key}"}
    try:
        r = requests.get("https://httpbin.org/bearer", headers=headers, timeout=10)
    except requests.exceptions.RequestException as e:
        print("Network problem:", e)
        return None

    if r.status_code == 200:
        return r.json()
    return None
def call_secure_apicheck():
    keyfail = os.getenv("API_KEY_FAIL")   # for testing a wrong key
    if keyfail is None:
        print("API_KEY_FAIL is missing. Add it to .env")
        return None
    else:
        return keyfail
         
print(call_secure_api())
print(call_secure_apicheck())