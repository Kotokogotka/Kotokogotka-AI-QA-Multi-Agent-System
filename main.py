from fastapi import FastAPI
from pydantic import BaseModel

class BaseModel

app = FastAPI()


@app.get("/")
def root():
    return {
        "message": "Agent Lab is running",
        "status": "ok"
    }  

@app.get("/<agent>/status")
def agent_status(agent: str):
    return {
        "agent": agent,
        "status": "ready"
    }

@app.post("/<agent>/tasks")
def agent_tasks(agent: str, **kwargs):
    return {
    "received": True,
    "task": "Check payment",
    "priority": "high"
}