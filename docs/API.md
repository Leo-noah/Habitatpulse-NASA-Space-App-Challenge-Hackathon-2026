# API reference: local prototype

## Environment service

Base URL: http://127.0.0.1:8000

| Method | Path | Purpose |
|---|---|---|
| GET | /api/health | HTTP service health |
| GET | /api/v1/environment/dashboard | Environmental dashboard records |
| GET | /api/v1/medication-inventory | Inventory records |
| GET | /api/v1/health/checkins | Stored check-ins |
| POST | /api/v1/health/checkins | Create a check-in |

Dashboard query parameters:

- `module`: optional module code.
- `window`: `6h`, `24h`, `7d`, or `all`.
- `limit`: maximum record count; default 2000.

The dashboard time window is based on the newest database record,
which supports historical replay. It is not necessarily relative to now.

Check-in query parameters:

- `crew_code`: optional crew selection.
- `limit`: default 180.

## Evidence service

Base URL: http://127.0.0.1:8001

| Method | Path | Purpose |
|---|---|---|
| GET | /api/health | HTTP service health |
| GET | /api/v1/evidence/review | Review a stored symptom-bearing check-in |

Optional query parameter: `crew_code`.

Example:

```text
http://127.0.0.1:8001/api/v1/evidence/review?crew_code=CREW-01
```

The current selector prioritizes headache-bearing records before recency.
It does not simply select the newest check-in of every kind.

The successful evidence response includes:

- `status`
- `data_origin`
- `evaluated_checkin`
- `cards`
- `report`

The complete `report` contains more information than the presentation
cards. The current card adapter does not preserve every explanation field,
including conflicting evidence.

## Error handling

- Unknown routes return 404.
- Evidence review returns 404 when no matching symptom-bearing check-in exists.
- Database and other runtime failures can return 500.

Document actual request/response examples using a seeded demonstration
database before treating this as a complete API contract.

## Local configuration

The services currently bind to 127.0.0.1.

The configured frontend origin is http://localhost:5173.
CORS configuration is not authentication or authorization.

These instructions cover local development, not a public deployment.
