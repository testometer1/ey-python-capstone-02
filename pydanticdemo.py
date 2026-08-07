from pydantic import BaseModel, Field


class User(BaseModel):
    id: int
    name: str = Field(
        pattern="^[A-Za-z][A-Za-z0-9_.]*$",
    )
    department: str = "Math"

user1 = User(id=123, name="vaibhav")

print(user1)
print(user1.model_dump())

# resData = response.json()
# user = User(**resData)

