from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int

@app.post('/create-user')
def create_user(user:User):
    return {
        "message":"User Created",
        "data":user
    }

@app.get('/users')
def get_users():
    return {
        "message":"This is dec 12"
    }

@app.get('/get-list')
def get_list(name: str, age: int):
    return {
        "name": "John roy",
        "age": 34
    }