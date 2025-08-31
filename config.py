import os

CANOPY_BASE_URL = os.getenv("CANOPY_BASE_URL", "https://api.usecanopy.com").rstrip("/")
CANOPY_AUTH_URL = os.getenv("CANOPY_AUTH_URL", f"{CANOPY_BASE_URL}/oauth/token")
CANOPY_CLIENT_ID = os.getenv("CANOPY_CLIENT_ID", "")
CANOPY_CLIENT_SECRET = os.getenv("CANOPY_CLIENT_SECRET", "")
CANOPY_TIMEOUT = int(os.getenv("CANOPY_TIMEOUT", "20"))

# Paths may be adjusted as Canopy endpoints evolve; keep configurable
CANOPY_POLICIES_PATH = os.getenv("CANOPY_POLICIES_PATH", "/v1/policies")
CANOPY_LINK_SESSION_PATH = os.getenv("CANOPY_LINK_SESSION_PATH", "/v1/link/sessions")