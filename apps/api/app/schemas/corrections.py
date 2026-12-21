from datetime import datetime
from typing import Any
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class CorrectionCreate(BaseModel):
    entity_type: str = Field(min_length=2, max_length=80)
    entity_id: str = Field(min_length=1, max_length=100)
    field_name: str = Field(min_length=1, max_length=100)
    original_value: dict[str, Any]
    proposed_value: dict[str, Any]
    reason: str = Field(min_length=5, max_length=4000)


class CorrectionPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    entity_type: str
    entity_id: str
    field_name: str
    original_value: dict[str, Any]
    proposed_value: dict[str, Any]
    reason: str
    status: str
    requester_user_id: UUID
    reviewed_by_user_id: UUID | None
    reviewed_at: datetime | None


class CorrectionReview(BaseModel):
    decision: str = Field(pattern="^(APPROVED|REJECTED)$")
    comments: str | None = Field(default=None, max_length=2000)
