from pydantic import BaseModel
from rich import print

class User(BaseModel):
    name:str           # https://errors.pydantic.dev/2.10/u/class-not-fully-defined
    age:int 

user = User(name="A.Ahad", age=30)   # This will raise a validation error because age is not an integer
print(user)


