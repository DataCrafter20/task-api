from fastapi import FastAPI, status, Request, Response
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, field_validator

app=FastAPI(title="Task API", description="A simple CRUD API for managing tasks", version="1.0")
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
class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None

tasks = [{"id":1,"title":"learn API","done":False},
         {"id":2,"title":"practise python","done":True},
         {"id":3,"title":"build CRUD API","done":False}
        ]
@app.get("/",
    summary="Get API information",
    description="Returns the API name, version and a list of the main endpoints."
)
def home():
    return {"name": "task api", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health",
    summary="Check API health",
    description="Returns a simple status message confirming that the API is running."
)
def health_check():
    return {"status":"ok"}
@app.get("/tasks",
    summary="Get all tasks",
    description="Returns a list of all tasks currently stored in memory."
)
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}",
    summary="Get a task by ID",
    description="Returns the task with the given ID. Returns 404 with a JSON error message if no task has that ID."
)
def get_task(task_id: int):
    for task in tasks:
        if task["id"]==task_id:
            return task

    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})  

@app.post("/tasks",
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Creates a task using the supplied title. The task is initially marked as not done. Returns 400 if the title is missing or empty."
)
def create_task(task: TaskCreate):
    h_id=0
    for existing_task in tasks:
        if existing_task["id"] > h_id:
            h_id = existing_task["id"]
    new_id = h_id+1

    new_task = {"id":new_id,"title":task.title,"done":False}
    tasks.append(new_task)
    return new_task

@app.put("/tasks/{task_id}",
    summary="Update an existing task",
    description="Updates the title and/or done status of an existing task. At least one field must be supplied. Returns 400 for an empty body, an empty title or an invalid value and 404 if the task does not exist."
)
def update_task(task_id: int, updated_data: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            if len(updated_data.model_fields_set) == 0:
                return JSONResponse(status_code=400, content={"error": "At least one field must be provided"})

            if "title" in updated_data.model_fields_set:
                if updated_data.title is None or not updated_data.title.strip():
                    return JSONResponse(status_code=400,content={"error": "Title cannot be empty"})
                task["title"] = updated_data.title

            if "done" in updated_data.model_fields_set:
                if updated_data.done is None:
                    return JSONResponse(status_code=400,content={"error": "Done must be true or false"})
                task["done"] = updated_data.done

            return task

    return JSONResponse(status_code=404,content={"error": f"Task {task_id} not found"}) 

@app.delete("/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Deletes the task with the given ID from memory. Returns 204 No Content with an empty body on success or 404 if the task does not exist."
)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    return JSONResponse(status_code=404,content={"error":f"Task {task_id} not found"})

