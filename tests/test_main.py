import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base

# Banco de dados em memória para testes
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_create_task():
    response = client.post("/tasks", json={"title": "Estudar FastAPI", "description": "Unidade 2 do curso"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Estudar FastAPI"
    assert data["completed"] is False


def test_list_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_task():
    # Cria uma tarefa primeiro
    create_resp = client.post("/tasks", json={"title": "Tarefa de teste"})
    task_id = create_resp.json()["id"]

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["id"] == task_id


def test_get_task_not_found():
    response = client.get("/tasks/99999")
    assert response.status_code == 404


def test_update_task():
    create_resp = client.post("/tasks", json={"title": "Tarefa para atualizar"})
    task_id = create_resp.json()["id"]

    response = client.put(f"/tasks/{task_id}", json={"completed": True})
    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_delete_task():
    create_resp = client.post("/tasks", json={"title": "Tarefa para deletar"})
    task_id = create_resp.json()["id"]

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Confirma que foi deletada
    get_resp = client.get(f"/tasks/{task_id}")
    assert get_resp.status_code == 404


def test_filter_by_status():
    client.post("/tasks", json={"title": "Tarefa pendente"})
    create_resp = client.post("/tasks", json={"title": "Tarefa concluída"})
    task_id = create_resp.json()["id"]
    client.put(f"/tasks/{task_id}", json={"completed": True})

    pending = client.get("/tasks?completed=false")
    done = client.get("/tasks?completed=true")

    assert all(not t["completed"] for t in pending.json())
    assert all(t["completed"] for t in done.json())
