import logging
from typing import Any, Dict

from fastapi import APIRouter, HTTPException, Query

from app.core.third_party_integrations.insurance_rate.api._base import CanopyHTTP
from app.core.third_party_integrations.insurance_rate.api._requests import PoliciesQuery
from app.core.third_party_integrations.insurance_rate.config import CANOPY_POLICIES_PATH

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/insurance/canopy", tags=["insurance-canopy"])


@router.get("/health")
async def health() -> Dict[str, Any]:
    client = CanopyHTTP()
    # Don't force token fetch to consider config-only health
    return {
        "base_url": client.base_url,
        "has_client_id": bool(client.client_id),
        "has_client_secret": bool(client.client_secret),
        "timeout": client.timeout,
        "healthy": bool(client.base_url),
    }


@router.get("/policies")
async def list_policies(
    account_id: str | None = Query(default=None),
    carrier: str | None = Query(default=None),
    limit: int | None = Query(default=20),
):
    q = PoliciesQuery(account_id=account_id, carrier=carrier, limit=limit)
    client = CanopyHTTP()
    try:
        return client.get(CANOPY_POLICIES_PATH, params=q.model_dump(exclude_none=True))
    except Exception as e:
        logger.exception("Canopy policies error")
        raise HTTPException(status_code=502, detail=str(e))
