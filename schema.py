"""Response Schema"""
from typing import Any, Dict, List, Optional

from pydantic import BaseModel

JSONMapping = Dict[str, Any]
JSONList = List[JSONMapping]


class APIResponse(BaseModel):
    """API response Model."""
    success: bool
    status_code: int
    payload: Optional[JSONMapping | JSONList] = None
    error: Optional[str] = None
