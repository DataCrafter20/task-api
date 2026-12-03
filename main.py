from fastapi import FastAPI, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, field_validator

app=FastAPI()
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=400, content={"error": "Invalid task data"})

class TaskCreate(BaseModel):
    title: str

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if not value.strip():
            raise ValueError("title cannot be empty")
        return value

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

@app.post("/tasks",status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    h_id=0
    for existing_task in tasks:
        if existing_task["id"] > h_id:
            h_id = existing_task["id"]
    new_id = h_id+1

    new_task = {"id":new_id,"title":task.title,"done":False}
    tasks.append(new_task)
    return new_task
    


