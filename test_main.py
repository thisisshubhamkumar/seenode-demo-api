from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_root(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to the Seenode Demo Task API"


def test_health(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_task_crud_flow(client: TestClient):
    # Create
    create_resp = client.post(
        "/tasks",
        json={"title": "Test Seenode", "description": "Verify PostgreSQL persistence"},
    )
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["title"] == "Test Seenode"
    assert created["completed"] is False
    task_id = created["id"]

    # List
    list_resp = client.get("/tasks")
    assert list_resp.status_code == 200
    assert len(list_resp.json()) == 1

    # Get single
    get_resp = client.get(f"/tasks/{task_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == task_id

    # Delete
    del_resp = client.delete(f"/tasks/{task_id}")
    assert del_resp.status_code == 204

    # Confirm deleted
    missing_resp = client.get(f"/tasks/{task_id}")
    assert missing_resp.status_code == 404
