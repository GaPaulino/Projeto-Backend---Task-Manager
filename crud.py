from sqlalchemy.orm import Session
from models import Task

def list_tasks_db(db: Session):
    return db.query(Task).all()

def create_task_db(db: Session, title: str, description: str, priority: str):
    priority_map = {"Baixa": 1, "Média": 2, "Alta": 3}
    priority_value = priority_map.get(priority, 1)

    new_task = Task(
        title=title,
        description=description,
        priority=priority_value,
        done=False
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def update_task_db(db: Session, task_id: int, title: str = None, description: str = None, done: bool = None, priority: str = None):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return None

    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if done is not None:
        task.done = done
    if priority is not None:
        priority_map = {"Baixa": 1, "Média": 2, "Alta": 3}
        task.priority = priority_map.get(priority, task.priority)

    db.commit()
    db.refresh(task)
    return task

def delete_task_db(db: Session, task_id: int):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()