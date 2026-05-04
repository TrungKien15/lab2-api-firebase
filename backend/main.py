from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

tasks = []

@app.get("/")
def home():
    return {"message": "server ok"}

@app.get("/health")
def health():
    return {"status": "running"}

@app.post("/tasks")
def add_task(task: dict):
    tasks.append(task)
    return {"message": "added"}

@app.get("/tasks")
def get_tasks():
    return tasks