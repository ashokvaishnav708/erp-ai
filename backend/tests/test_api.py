from fastapi.testclient import TestClient

from src.main import app

def test_health():
    with TestClient(app) as c: 
        health_status = c.request(method="GET", url="/api/health")
        print(health_status)
        assert c.request(method="GET", url="/api/health")