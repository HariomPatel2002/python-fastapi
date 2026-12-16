from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False


class TodoUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


todos: list[Todo] = []


@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(todo: Todo):
    todos.append(todo)
    return {
        "message": "Todo added successfully",
        "data": todo,
    }


@app.get("/todos")
def get_todos():
    return todos


@app.get("/todos/{todo_id}")
def get_todo_by_id(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.put("/todos/{todo_id}")
def replace_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            updated_todo.id = todo_id
            todos[index] = updated_todo
            return {
                "message": "Todo updated successfully",
                "data": updated_todo,
            }
    raise HTTPException(status_code=404, detail="Todo not found")


@app.patch("/todos/{todo_id}")
def update_todo_partial(todo_id: int, patch_data: TodoUpdate):
    for todo in todos:
        if todo.id == todo_id:
            updates = patch_data.model_dump(exclude_unset=True)
            for field, value in updates.items():
                setattr(todo, field, value)
            return {
                "message": "Todo updated successfully",
                "data": todo,
            }
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return
    raise HTTPException(status_code=404, detail="Todo not found")
