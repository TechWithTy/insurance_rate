# Insurance Rate – Canopy API

Fetch insurance policy data via Canopy Connect (P&C).

## Environment
- CANOPY_BASE_URL=https://api.usecanopy.com
- CANOPY_AUTH_URL=https://api.usecanopy.com/oauth/token
- CANOPY_CLIENT_ID=<your_client_id>
- CANOPY_CLIENT_SECRET=<your_client_secret>
- CANOPY_TIMEOUT=20
- CANOPY_POLICIES_PATH=/v1/policies
- CANOPY_LINK_SESSION_PATH=/v1/link/sessions

## Endpoints (served by this app)
Base prefix: `/insurance/canopy`
- GET `/health`
- GET `/policies?account_id=...&carrier=...&limit=20`

## Quickstart (via this app)
Health:
```bash
curl -sS "http://localhost:8000/insurance/canopy/health"