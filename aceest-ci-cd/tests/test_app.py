import pytest
import requests
import multiprocessing
import time
from app import app

@pytest.fixture(scope="session", autouse=True)
def start_server():
    proc = multiprocessing.Process(target=app.run, kwargs={"host":"0.0.0.0","port":5001})
    proc.start()
    time.sleep(1.0)
    yield
    proc.terminate()
    proc.join()

BASE = "http://127.0.0.1:5001"

def test_health():
    r = requests.get(f"{BASE}/health", timeout=3)
    assert r.status_code == 200
    assert r.json().get("status") == "ok"

def test_user_save_and_reset():
    r = requests.post(f"{BASE}/user", json={"name":"Test","regn_id":"T1","age":30,"gender":"M","height_cm":170,"weight_kg":70})
    assert r.status_code == 200
    j = r.json()
    assert j["user"]["bmi"] is not None
    r2 = requests.post(f"{BASE}/reset")
    assert r2.status_code == 200

def test_add_workout_and_summary():
    r = requests.post(f"{BASE}/workout", json={"category":"Workout","exercise":"Push-ups","duration_min":10})
    assert r.status_code == 200
    r2 = requests.get(f"{BASE}/summary")
    assert r2.status_code == 200
    body = r2.json()
    assert "Workout" in body["totals"]
    assert body["lifetime_total"] >= 0
