from typing import Any, Dict, List, TypedDict


class Policy(TypedDict, total=False):
    policy_id: str
    carrier: str
    policy_number: str
    premium: float
    effective_date: str
    expiration_date: str
    product_type: str


class PoliciesResponse(TypedDict, total=False):
    items: List[Policy]
    next_cursor: str