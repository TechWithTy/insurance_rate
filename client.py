from typing import Any, Dict, Optional

from app.core.third_party_integrations.insurance_rate.api._base import CanopyHTTP
from app.core.third_party_integrations.insurance_rate.config import CANOPY_POLICIES_PATH


class InsuranceRateClient:
    def __init__(
        self,
        base_url: Optional[str] = None,
        client_id: Optional[str] = None,
        client_secret: Optional[str] = None,
        timeout: Optional[int] = None,
    ) -> None:
        self.http = CanopyHTTP(
            base_url=base_url,
            client_id=client_id,
            client_secret=client_secret,
            timeout=timeout,
        )

    def health(self) -> Dict[str, Any]:
        return {
            "base_url": self.http.base_url,
            "has_client_id": bool(self.http.client_id),
            "has_client_secret": bool(self.http.client_secret),
            "timeout": self.http.timeout,
            "healthy": bool(self.http.base_url),
        }

    def list_policies(self, params: Dict[str, Any]) -> Dict[str, Any]:
        return self.http.get(CANOPY_POLICIES_PATH, params=params)