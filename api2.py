import requests
import json

url = "https://api.restful-api.dev/objects"

jsonRequest = '''
{
  "name": "Vaibhav Apple Macbook",
  "data": {
    "year": 2019,
    "price": 1849.99,
    "CPU model": "Intel Core i9",
    "Hard disk size": "1 TB"
  }
}
'''

response = requests.post(url,
              headers={"Content-Type": "application/json"},
              data=jsonRequest)

print(response.status_code)
print(response.json())

