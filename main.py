from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from exceptions import TaskNotFound

app = FastAPI()

tasks = [
    {"id": 1, "title": "Learn Python"},
    {"id": 2, "title": "Learn FastAPI"},
    {"id": 3, "title": "Learn SQL"}
]


@app.exception_handler(TaskNotFound)
async def task_not_found_handler(request: Request, exc: TaskNotFound):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Task Not Found",
            "message": str(exc)
        }
    )


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise TaskNotFound(task_id)
