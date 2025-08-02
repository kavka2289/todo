import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

tasks = [
    {
        "id": 1,
        "title": "Купить хлеб",
        "completed": False,
    },
]

next_id = 2 

class TaskCreate(BaseModel):
    title: str
    completed: bool = False

class Task(TaskCreate):
    id: int

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks

@app.post("/tasks", response_model=Task)
def add_task(newtask: TaskCreate):
    global next_id
    task = {
        "id": next_id,
        "title": newtask.title,
        "completed": newtask.completed,
    }
    tasks.append(task)
    next_id += 1
    return task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskCreate):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["completed"] = updated_task.completed
            return task
    raise HTTPException(status_code=404, detail="Задача не найдена")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    initial_count = len(tasks)
    tasks[:] = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == initial_count:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return {"result": "Задача удалена"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
