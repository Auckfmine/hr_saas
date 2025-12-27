"""
Base Pydantic schemas for all API models.

All schemas should inherit from these base classes for consistency.
"""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """
    Base Pydantic schema with common configuration.

    All schemas should inherit from this.
    """

    model_config = ConfigDict(
        from_attributes=True,  # Allow creation from ORM models
        populate_by_name=True,
        use_enum_values=True,
        validate_assignment=True,
    )


class TimestampSchema(BaseSchema):
    """Schema with timestamp fields."""

    created_at: datetime
    updated_at: datetime


class TenantSchema(TimestampSchema):
    """
    Schema for tenant-aware resources.

    Includes tenant_id and timestamps.
    """

    tenant_id: UUID


class ResourceSchema(TenantSchema):
    """
    Complete resource schema with ID, tenant_id, and timestamps.

    Use this as base for all domain resource responses.
    """

    id: UUID
