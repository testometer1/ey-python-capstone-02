import json


json_data = '''
            {"id": 101,
            "name": "Alice Johnson",
             "email": "alice.j@example.com"}
           '''

mydata = json.loads(json_data)

# loads = read data from string
# load = read data from file

with open("emp.json","r") as file:
    data = json.load(file)

#data = json.loads(json_data)
print(type(data))
print(data)
print(data["id"])
print(data["roles"])

data["name"] = "vaibhav"


