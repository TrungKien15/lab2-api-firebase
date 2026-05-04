from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import firebase_admin
from firebase_admin import credentials, firestore


cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "server ok"}

@app.get("/health")
def health():
    return {"status": "running"}


@app.post("/tasks")
def add_task(task: dict):
    db.collection("tasks").add(task)
    return {"message": "added"}


@app.get("/tasks/{user_id}")
def get_tasks(user_id: str):
    docs = db.collection("tasks").where("userId", "==", user_id).stream()
    data = []
    for d in docs:
        data.append(d.to_dict())
    return data