from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud, models, schemas
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="Micro-API de Gerenciamento de Tarefas desenvolvida com FastAPI e SQLite, com apoio de IA Generativa.",
    version="1.0.0",
)


@app.get("/", tags=["Root"])
def root():
    return {"message": "Bem-vindo à Todo API! Acesse /docs para a documentação interativa."}


@app.post("/tasks", response_model=schemas.TaskResponse, status_code=201, tags=["Tasks"])
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Cria uma nova tarefa."""
    return crud.create_task(db=db, task=task)


@app.get("/tasks", response_model=List[schemas.TaskResponse], tags=["Tasks"])
def list_tasks(
    completed: Optional[bool] = Query(None, description="Filtra por status: true=concluídas, false=pendentes"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """Lista todas as tarefas. Pode filtrar por status de conclusão."""
    if completed is not None:
        return crud.get_tasks_by_status(db, completed=completed)
    return crud.get_tasks(db, skip=skip, limit=limit)


@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse, tags=["Tasks"])
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Busca uma tarefa pelo ID."""
    task = crud.get_task(db, task_id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task


@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse, tags=["Tasks"])
def update_task(task_id: int, task_update: schemas.TaskUpdate, db: Session = Depends(get_db)):
    """Atualiza título, descrição ou status de conclusão de uma tarefa."""
    task = crud.update_task(db, task_id=task_id, task_update=task_update)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task


@app.delete("/tasks/{task_id}", status_code=204, tags=["Tasks"])
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Remove uma tarefa pelo ID."""
    deleted = crud.delete_task(db, task_id=task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
