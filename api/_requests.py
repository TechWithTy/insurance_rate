from typing import Optional

from pydantic import BaseModel, Field


class PoliciesQuery(BaseModel):
    account_id: Optional[str] = Field(None, description="Canopy account identifier")
    carrier: Optional[str] = Field(None, description="Filter by carrier name")
    limit: Optional[int] = Field(20, description="Max policies to return")

1