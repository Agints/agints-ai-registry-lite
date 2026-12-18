from __future__ import annotations
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["AI_REG_DB_PATH"] = str(Path(tempfile.gettempdir()) / "test_ai_reg_lite.db")
from fastapi.testclient import TestClient
import db
from server import app

client = TestClient(app)

def setup_module() -> None:
    if db.DB_PATH.exists():
        db.DB_PATH.unlink()
    db.init_db()

def test_health() -> None:
    assert client.get("/health").json()["status"] == "ok"

def test_list_systems() -> None:
    r = client.get("/api/systems")
    assert r.status_code == 200
    assert len(r.json()["systems"]) == 3

def test_register_high_risk_system() -> None:
    r = client.post("/api/systems", json={"system_id": "AI-TEST-1", "name": "Grant Scorer", "domain": "Grants", "affects_public_benefits": True, "uses_biometrics": False, "interacts_with_citizens": False})
    assert r.status_code == 201
    assert r.json()["risk_tier"] == "HIGH_RISK"
    assert r.json()["dpia_status"] == "REQUIRED"

def test_csv_formula_neutralization() -> None:
    client.post("/api/systems", json={"system_id": "AI-CSV-1", "name": "=CMD()", "domain": "Ops", "affects_public_benefits": False, "uses_biometrics": False, "interacts_with_citizens": False})
    r = client.get("/api/export/register.csv")
    assert r.status_code == 200
    assert "'=CMD()" in r.text
