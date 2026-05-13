from fastapi import FastAPI, WebSocket
import asyncio
import uuid
import os
import json
import zipfile

app = FastAPI(title="CodeGenesis Q Export Engine V3")

BASE_DIR = "generated/projects"

# ---------------- PROJECT ----------------
def create_project(prompt: str):
    project_id = str(uuid.uuid4())
    path = f"{BASE_DIR}/{project_id}"
    os.makedirs(path, exist_ok=True)

    manifest = {
        "project_id": project_id,
        "prompt": prompt
    }

    with open(f"{path}/manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)

    return project_id, path

# ---------------- ZIP EXPORT ----------------
def zip_project(project_path):
    zip_path = project_path + ".zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(project_path):
            for file in files:
                full_path = os.path.join(root, file)
                arcname = full_path.replace(project_path + "/", "")
                zipf.write(full_path, arcname)

    return zip_path

# ---------------- TASKS ----------------
def task_planner(prompt):
    return [
        ("architect", f"Design system: {prompt}"),
        ("frontend", f"Build UI: {prompt}"),
        ("backend", f"Build API: {prompt}")
    ]

# ---------------- FILES ----------------
def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

# ---------------- AGENTS ----------------
async def run_agent(agent, task, project_path):

    await asyncio.sleep(1)

    if agent == "frontend":
        file_path = f"{project_path}/frontend/App.tsx"
        write_file(file_path, f"export default function App() {{ return <h1>{task}</h1> }}")
        return f"🎨 Frontend → {file_path}"

    if agent == "backend":
        file_path = f"{project_path}/backend/server.py"
        write_file(file_path, f"print('Backend: {task}')")
        return f"⚙ Backend → {file_path}"

    if agent == "architect":
        file_path = f"{project_path}/docs/architecture.txt"
        write_file(file_path, f"Architecture:\n{task}")
        return f"🧠 Architecture → {file_path}"

    return f"{agent} done"

# ---------------- ORCHESTRATOR ----------------
@app.websocket("/ws/run")
async def run(ws: WebSocket):
    await ws.accept()

    prompt = await ws.receive_text()

    project_id, project_path = create_project(prompt)

    await ws.send_text(f"🧠 Project: {project_id}")
    await ws.send_text("📦 Generating project...")

    tasks = task_planner(prompt)

    for agent, task in tasks:
        result = await run_agent(agent, task, project_path)
        await ws.send_text("✅ " + result)

    zip_path = zip_project(project_path)

    await ws.send_text(f"📦 ZIP READY: {zip_path}")
    await ws.send_text("🚀 DOWNLOAD READY")
    await ws.close()
