from typing import Any, Dict, Optional

import requests

from app.core.third_party_integrations.insurance_rate.config import (
    CANOPY_AUTH_URL,
    CANOPY_BASE_URL,
    CANOPY_CLIENT_ID,
    CANOPY_CLIENT_SECRET,
    CANOPY_TIMEOUT,
)


class CanopyHTTP:
    def __init__(
        self,
        base_url: Optional[str] = None,
        client_id: Optional[str] = None,
        client_secret: Optional[str] = None,
        timeout: Optional[int] = None,
    ) -> None:
        self.base_url = (base_url or CANOPY_BASE_URL).rstrip("/")
        self.client_id = client_id or CANOPY_CLIENT_ID
        self.client_secret = client_secret or CANOPY_CLIENT_SECRET
        self.timeout = timeout or CANOPY_TIMEOUT
        self.session = requests.Session()
        self._access_token: Optional[str] = None

    def ensure_token(self) -> None:
        if self._access_token:
            return
        if not (self.client_id and self.client_secret):
            return
        data = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }
        resp = requests.post(CANOPY_AUTH_URL, data=data, timeout=self.timeout)
        resp.raise_for_status()
        token = resp.json().get("access_token")
        if token:
            self._access_token = token
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, path: str, params: Optional[Dict[str, Any]] = None, require_auth: bool = True) -> Dict[str, Any]:
        if require_auth:
            self.ensure_token()
        url = f"{self.base_url}{path}"
        resp = self.session.get(url, params=params, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()
