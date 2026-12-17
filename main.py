print("hello")
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = []

class User(BaseModel):
    name:str
    age:int

@app.post("/users")
def create_user(user_data: User):
    users.append(user_data)
    return {
        "message": "User added successfully",
        "data": user_data,
    }

@app.get('/users')
def get_users():
    if len(users)>0:
        return {
            "data":users
        }
    return {
        "message":"Record not found"
    }

@app.put("/users/{user_id}")
def update_user(user_id:int, user_data:User, notify:bool=False):
    if user_id < len(users):
        users[user_id] = user_data
        return {
                "message":"User Updated Successfully",
                "notify":notify,
                "data":users
            }
    return {
        "error": "User not Found"
    }
