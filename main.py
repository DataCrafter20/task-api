from fastapi.responses import JSONResponse
from fastapi import FastAPI
app=FastAPI()
tasks = [{"id":1,"title":"learn API","done":False},
         {"id":2,"title":"practise python","done":True},
         {"id":3,"title":"build CRUD API","done":False}
        ]
@app.get("/")
def home():
    return {
        "name": "task api",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health_check():
    return {
        "status":"ok"
        }
@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"]==task_id:
            return task

    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})   