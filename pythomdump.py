import json

# data = {
#   "id": 101,
#   "name": "Alice Johnson",
#   "email": "alice.j@example.com",
#   "is_active": True,
#   "roles": ["Admin", "User"],
#   "profile": {
#     "age": 28,
#     "theme": "dark"
#   }
# }

with open("emp.json", "r") as file:
  data = json.load(file)

data["name"] = "vaibhav"
print(data)

# json_data = json.dumps(data)
# print(type(json_data))
#
with open("emp.json","w") as file:
    json.dump(data, file,indent=4)

