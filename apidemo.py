import requests
import json

url = "https://api.restful-api.dev/objects"

response = requests.get(url, verify=False)
print(response.status_code)
data = response.json()


with open("data/mobile1.json", "w") as file:
    json.dump(data, file, indent=4)



