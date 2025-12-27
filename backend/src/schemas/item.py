"""
Item schemas - Pydantic models for API request/response.

Demonstrates:
- Input schema (create/update)
- Output schema (response)
- Proper separation of concerns
"""

from typing import Optional

from pydantic import Field

from src.schemas.base import BaseSchema, ResourceSchema


class ItemCreate(BaseSchema):
    """
    Schema for creating an item.

    Only includes fields that the user can provide.
    tenant_id, id, timestamps are set automatically.
    """

    name: str = Field(..., min_length=1, max_length=255, description="Item name")
    description: Optional[str] = Field(None, description="Item description")


class ItemUpdate(BaseSchema):
    """
    Schema for updating an item.

    All fields are optional for partial updates.
    """

    name: Optional[str] = Field(None, min_length=1, max_length=255, description="Item name")
    description: Optional[str] = Field(None, description="Item description")


class ItemResponse(ResourceSchema):
    """
    Schema for item response.

    Includes all fields from ResourceSchema:
    - id
    - tenant_id
    - created_at
    - updated_at
    Plus item-specific fields.
    """

    name: str
    description: Optional[str]
