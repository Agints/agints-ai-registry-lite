"""FastAPI application for Agints AI Registry Lite (Apache 2.0)."""

from __future__ import annotations

import csv
import io
import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, Field

import db

WEB_DIR = Path(__file__).parent / "web"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    db.init_db()
    yield


app = FastAPI(
    title="Agints AI Registry Lite",
    description="Open-source EU AI Act & sovereign AI governance registry core (Apache 2.0) by Agints.com.",
    version="1.0.0",
    lifespan=lifespan,
)


class RegisterSystemReq(BaseModel):
    system_id: str = Field(..., min_length=3, max_length=32)
    name: str = Field(..., min_length=2, max_length=120)
    domain: str = Field(..., min_length=2, max_length=80)
    affects_public_benefits: bool = False
    uses_biometrics: bool = False
    interacts_with_citizens: bool = True


def _csv_safe(val: Any) -> str:
    s = str(val if val is not None else "")
    return "'" + s if s and s[0] in ("=", "+", "-", "@", "\t", "\r") else s


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    db.init_db()
    return {"status": "ok", "service": "agints-ai-registry-lite"}


@app.get("/api/systems")
def api_list_systems(risk_tier: str = Query(default="")) -> dict[str, Any]:
    return {"systems": db.list_systems(risk_tier=risk_tier)}


@app.post("/api/systems", status_code=201)
def api_register_system(req: RegisterSystemReq) -> dict[str, Any]:
    try:
        return db.register_system(
            req.system_id, req.name, req.domain,
            req.affects_public_benefits, req.uses_biometrics, req.interacts_with_citizens,
        )
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail=f"System '{req.system_id}' already exists")


@app.get("/api/export/register.csv")
def api_export_csv() -> Response:
    rows = db.list_systems()
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["system_id", "name", "domain", "risk_tier", "dpia_status", "legal_basis", "updated_at"])
    for r in rows:
        w.writerow([_csv_safe(r[k]) for k in ["system_id", "name", "domain", "risk_tier", "dpia_status", "legal_basis", "updated_at"]])
    return Response(
        content=buf.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="eu-ai-register.csv"'},
    )
