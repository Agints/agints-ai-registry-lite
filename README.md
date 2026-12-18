# Agints AI Registry Lite

**Open-source EU AI Act & sovereign AI governance registry core (Apache 2.0)** by GESHA LLC (d/b/a [Agints.com](https://agints.com)).

Agints AI Registry Lite provides a lightweight, self-hosted FastAPI + SQLite AI system inventory, EU AI Act Annex III risk-tier classifier, DPIA compliance tracker, live `[NO | EN]` bilingual UI toggle, and formula-safe CSV exporter seeded with synthetic systems for the fictional **Nordic Civic Registry**.

---

## Core Capabilities (Lite Edition)

1. **EU AI Act System Registry**: Register and filter public-sector AI systems by risk tier (`HIGH_RISK`, `LIMITED`, `MINIMAL`) and DPIA status.
2. **Deterministic Annex III Risk Classifier**: Automatically classifies registered systems using transparent rule criteria (biometrics, essential public benefits, legal/judicial triage).
3. **Live `[NO | EN]` Bilingual UI Toggle**: Switch the sandbox interface between Norwegian and English in real time.
4. **Open JSON & Sanitized CSV Export**: Export the full AI register for transparency portals and compliance audits.
5. **REST API & OpenAPI Docs**: Built-in `GET /health` probe and interactive Swagger UI at `/docs`.

---

## Quickstart

```bash
docker compose up --build
```

Open [http://localhost:8000](http://localhost:8000) for the web UI and [http://localhost:8000/docs](http://localhost:8000/docs) for OpenAPI docs.

### Run Locally & Test

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -v
uvicorn server:app --host 127.0.0.1 --port 8000 --reload
```

---

## AI Registry Lite vs. Agints Enterprise Sovereign Governance

| Capability | AI Registry Lite (Apache 2.0) | Agints Enterprise Sovereign Governance |
| :--- | :--- | :--- |
| EU AI Act System Inventory & Risk Tiering | Included (SQLite) | Included (PostgreSQL 16 + full Annex III & GDPR Art. 35 workflows) |
| Live `[NO \| EN]` Bilingual UI Flipbox | Included | Included across 20+ UI regions, PDFs & audit exports |
| DPIA & NSM 2.1 Checklist Tracking | Basic status field | Automated DPIA drafting, document upload & SME sign-off gates |
| EEA Sovereign Enclave AI Assistant | Not included | Included (0% egress EEA enclave + Admin web-grounding toggle) |
| Agency SSO, RBAC & Hash-Chained Audit | Local sandbox only | ID-porten / Entra ID SSO + SHA-256 tamper-evident audit ledger |

Need full EEA-sovereign EU AI Act & NSM 2.1 governance deployment? Visit [https://agints.com/products/](https://agints.com/products/) or email **info@agints.com**.

---

## License

Licensed under the **Apache License, Version 2.0**. See [LICENSE](./LICENSE).
