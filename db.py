"""SQLite persistence and EU AI Act risk tiering for Agints AI Registry Lite."""

from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DB_PATH = Path(os.environ.get("AI_REG_DB_PATH", "ai_registry_lite.db"))

SEED_SYSTEMS = [
    ("AI-REG-001", "Benefit Eligibility Triage Assistant", "Public Benefits", "HIGH_RISK", "VERIFIED", "Annex III §5(a) — Essential public assistance eligibility"),
    ("AI-REG-002", "Registry Document OCR Classifier", "Document Intake", "LIMITED", "IN_REVIEW", "Art. 50 — Automated document classification with human review"),
    ("AI-REG-003", "Citizen FAQ Search Widget", "Information Desk", "MINIMAL", "NOT_REQUIRED", "Art. 95 — Voluntary code of conduct"),
]


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS ai_systems (
                system_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                domain TEXT NOT NULL,
                risk_tier TEXT NOT NULL,
                dpia_status TEXT NOT NULL,
                legal_basis TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        now = datetime.now(timezone.utc).isoformat()
        for row in SEED_SYSTEMS:
            conn.execute(
                "INSERT OR IGNORE INTO ai_systems (system_id, name, domain, risk_tier, dpia_status, legal_basis, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (*row, now),
            )


def classify_risk(affects_public_benefits: bool, uses_biometrics: bool, interacts_with_citizens: bool) -> tuple[str, str]:
    if uses_biometrics or affects_public_benefits:
        return "HIGH_RISK", "EU AI Act Annex III — High-risk public-sector decision support (DPIA required)"
    if interacts_with_citizens:
        return "LIMITED", "EU AI Act Art. 50 — Transparency disclosure required"
    return "MINIMAL", "EU AI Act Art. 95 — Minimal risk administrative tool"


def list_systems(risk_tier: str = "") -> list[dict[str, Any]]:
    with get_conn() as conn:
        if risk_tier:
            rows = conn.execute("SELECT * FROM ai_systems WHERE risk_tier = ? ORDER BY system_id", (risk_tier,)).fetchall()
        else:
            rows = conn.execute("SELECT * FROM ai_systems ORDER BY system_id").fetchall()
    return [dict(r) for r in rows]


def register_system(system_id: str, name: str, domain: str, affects_public_benefits: bool, uses_biometrics: bool, interacts_with_citizens: bool) -> dict[str, Any]:
    tier, basis = classify_risk(affects_public_benefits, uses_biometrics, interacts_with_citizens)
    dpia = "REQUIRED" if tier == "HIGH_RISK" else "NOT_REQUIRED"
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO ai_systems (system_id, name, domain, risk_tier, dpia_status, legal_basis, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (system_id, name, domain, tier, dpia, basis, now),
        )
        row = conn.execute("SELECT * FROM ai_systems WHERE system_id = ?", (system_id,)).fetchone()
    return dict(row)
