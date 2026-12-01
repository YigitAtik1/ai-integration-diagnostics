# AI-Powered Integration Diagnostics

A Python-based integration diagnostic platform that collects structured events, validates input data, and identifies probable causes of integration failures through deterministic diagnostic rules.

The project aims to evolve toward event correlation and AI-assisted diagnostic reasoning.

**Status:** Active Development — Phase 2: Deterministic Diagnostic Engine

**Next Milestone:** PostgreSQL Event Persistence

## Current Capabilities

- REST API and structured event ingestion
- Data type and domain-specific validation
- Independent deterministic diagnostic engine
- HTTP authentication, authorization, and server-side failure diagnostics
- Structured diagnostic results with evidence and recommended actions
- Automated unit, integration, and boundary value testing

## Architecture

```text
External Systems
       |
       v
FastAPI — API Layer
       |
       v
Pydantic — Validation Layer
       |
       v
Deterministic Diagnostic Engine
       |
       v
Structured Diagnostic Response
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Backend development |
| FastAPI | REST API |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| HTTPX2 | HTTP testing |
| Linux / WSL 2 | Development environment |

## Repository Structure

```text
ai-integration-diagnostics/
├── src/
│   ├── main.py
│   ├── models.py
│   └── diagnostics.py
├── tests/
│   ├── test_api.py
│   └── test_diagnostics.py
├── docs/
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

```bash
git clone https://github.com/YigitAtik1/ai-integration-diagnostics.git
cd ai-integration-diagnostics

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
python -m uvicorn src.main:app --reload
```

Interactive API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health check |
| POST | /events | Receive, validate, and diagnose integration events |

### Example Request

```bash
curl -X POST http://127.0.0.1:8000/events \
  -H "Content-Type: application/json" \
  -d '{
    "service": "payment-api",
    "endpoint": "/payments",
    "status_code": 401,
    "response_time_ms": 125.5,
    "success": false,
    "retry_count": 1
  }'
```

### Example Response

```json
{
  "message": "Event Received",
  "event": {
    "service": "payment-api",
    "endpoint": "/payments",
    "status_code": 401,
    "response_time_ms": 125.5,
    "success": false,
    "retry_count": 1
  },
  "diagnostic": {
    "rule_id": "HTTP-001",
    "category": "authentication_failure",
    "severity": "error",
    "probable_cause": "Invalid or missing authentication credentials",
    "evidence": ["Status code: 401"],
    "recommended_action": "Verify authentication credentials and try again"
  }
}
```

Valid events return HTTP 200. Invalid request data returns HTTP 422.

The event status code represents the external system's response, not the diagnostic API's response.

## Supported Diagnostic Rules

| Rule ID | Trigger | Category |
|---|---|---|
| HTTP-001 | 401 | authentication_failure |
| HTTP-002 | 403 | authorization_failure |
| HTTP-003 | 500–599 | server_side_failure |

Diagnostic results represent probable causes, not confirmed root causes. Events without a matching rule return `null`.

## Testing

```bash
python -m pip check
python -m pytest -v
```

| Test Category | Cases | Status |
|---|---:|---|
| API validation and integration | 16 | PASS |
| Diagnostic rule matching | 6 | PASS |
| Diagnostic no-match scenarios | 5 | PASS |
| Total | 27 | PASS |

**Latest verification:** 27 passed, 0 warnings.

## Development Roadmap

- [x] Development environment and API foundation
- [x] Structured event modeling and validation
- [x] Initial deterministic diagnostic engine
- [x] Diagnostic engine integration with REST API
- [x] Parametrized unit and integration tests
- [ ] PostgreSQL event persistence
- [ ] Historical event retrieval and correlation
- [ ] Integration failure simulation
- [ ] Extended diagnostic rules and modular architecture
- [ ] LLM-assisted diagnostic reasoning
- [ ] MCP and agentic integration
- [ ] Docker, CI/CD, and cloud deployment

## Engineering Principles

- Evidence-driven diagnostics
- Deterministic analysis before AI inference
- Separation of concerns
- Testable and maintainable architecture
- Incremental implementation

## Known Limitations

- Diagnostic coverage is limited to three HTTP failure categories.
- Events and diagnostic results are not persisted.
- Cross-field validation and event correlation are not implemented.
- Failures without HTTP responses require additional modeling.
- AI-assisted diagnostics and production deployment are pending.

---

This repository is under active development.