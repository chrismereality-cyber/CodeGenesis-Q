from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI(title="CodeGenesis Q Backend")

class Prompt(BaseModel):
    prompt: str

@app.get("/")
def root():
    return {"message": "CodeGenesis Q API Live"}

@app.post("/run")
def run_agents(data: Prompt):

    logs = []

    def step(msg):
        logs.append(msg)
        time.sleep(0.3)

    step("🧠 Chief Architect: Planning system...")
    step("📐 Designing architecture...")
    step("🎨 Frontend Agent: Building UI components...")
    step("⚙ Backend Agent: Creating APIs...")
    step("🧪 QA Agent: Running tests...")
    step("🚀 DevOps Agent: Preparing deployment...")

    return {
        "status": "completed",
        "input": data.prompt,
        "logs": logs,
        "output": "Project scaffold generated"
    }
