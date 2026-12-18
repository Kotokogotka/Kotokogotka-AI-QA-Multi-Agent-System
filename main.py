import uuid
from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()

class AgentTask(BaseModel):
    task: str
    priority: str

# Хранилище задач, живет пока жив процес
tasks = {}

@app.get("/")
def root():
    return {
        "message": "Agent Lab is running",
        "status": "ok"
    }  

@app.get("/{agent}/status")
def agent_status(agent: str):
    return {
        "agent": agent,
        "status": "ready"
    }

@app.post("/{agent}/tasks", status_code=status.HTTP_202_ACCEPTED)
def create_task(agent: str, data: AgentTask):
    task_id = str(uuid.uuid4())
    tasks[task_id] = {
        "task_id": task_id,
        "agent": agent,
        "task": data.task,
        "priority": data.priority,
        "status": "pending",
    }
    return {"task_id": task_id, "status": "pending"}


