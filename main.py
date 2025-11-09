from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import Base, engine, SessionLocal
from models import Task
from crud import list_tasks_db, create_task_db, update_task_db, delete_task_db

Base.metadata.create_all(bind=engine)

app = FastAPI()

class TaskInput(BaseModel):
    title: str
    description: str
    priority: str
    done: bool = False

def get_db():
    db = SessionLocal()
    try:
        #yield é usado para criar um gerador que fornece a sessão do banco de dados
        yield db
    #finally é usado para garantir que a sessão seja fechada após o uso, para garantir a liberação de recursos
    finally:
        db.close()

@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return list_tasks_db(db)

@app.post("/tasks")
def add_task(task: TaskInput, db: Session = Depends(get_db)):
    return create_task_db(db, task.title, task.description, task.priority)

@app.put("/tasks/{task_id}")
def modify_task(task_id: int, task: TaskInput, db: Session = Depends(get_db)):
    updated = update_task_db(db, task_id, task.title, task.description, task.done, task.priority)
    if updated:
        return updated
    return {"error": "Tarefa não encontrada."}

@app.delete("/tasks/{task_id}")
def remove_task(task_id: int, db: Session = Depends(get_db)):
    delete_task_db(db, task_id)
    return {"message": "Tarefa deletada."}
