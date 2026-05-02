from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId
import os 
from dotenv import load_dotenv

app = FastAPI()

# Allow the UI to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

load_dotenv()  
MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000, connectTimeoutMS=10000)  # Add timeouts
db = client.task_tracker  
collection = db.tasks

# Pydantic model for data validation
class Task(BaseModel):
    title: str
    status: str

# 1. CREATE
@app.post("/tasks/")
def create_task(task: Task):
    task_dict = task.dict()
    result = collection.insert_one(task_dict)
    return {"id": str(result.inserted_id), "message": "Task created"}

# 2. READ
@app.get("/tasks/")
def get_tasks():
    tasks = []
    for task in collection.find():
        tasks.append({"id": str(task["_id"]), "title": task["title"], "status": task["status"]})
    return tasks

# 3. UPDATE
@app.put("/tasks/{task_id}")
def update_task(task_id: str, task: Task):
    result = collection.update_one(
        {"_id": ObjectId(task_id)}, 
        {"$set": {"title": task.title, "status": task.status}}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task updated"}

# 4. DELETE
@app.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    result = collection.delete_one({"_id": ObjectId(task_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}