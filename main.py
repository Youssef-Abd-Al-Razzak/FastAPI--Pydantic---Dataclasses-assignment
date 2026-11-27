from dataclasses import asdict
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from models import Task
from schemas import TaskCreate, TaskResponse, TaskUpdate

app = FastAPI()
tasks: dict[int, Task] = {}
@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/docs")

@app.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate):
    task_dict = task.model_dump()
    task_id = len(tasks) + 1
    while task_id in tasks:
        task_id += 1
    new_task = Task(task_id=task_id, **task_dict)
    tasks[task_id] = new_task
    return TaskResponse(**asdict(new_task))

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    result = []
    for task in tasks.values():
        result.append(TaskResponse(**asdict(task)))
    return result

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return {"message": "Task deleted successfully"}

@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    update_data = task_update.model_dump(exclude_unset=True, exclude_none=True)
    old_task = asdict(tasks[task_id])
    old_task.update(update_data)
    new_task = Task(**old_task)
    tasks[task_id] = new_task
    return TaskResponse(**asdict(new_task))

if __name__ == "__main__":
    import threading
    import webbrowser
    import uvicorn
    threading.Timer(1.5, lambda: webbrowser.open("http://127.0.0.1:8000/docs")).start()
    uvicorn.run("main:app", reload=True)