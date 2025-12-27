"""
Base SQLAlchemy models with tenant isolation support.

All domain models MUST inherit from TenantMixin to ensure tenant isolation.
This is a critical architectural invariant.
"""

import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declared_attr

from src.core.database import Base


class TimestampMixin:
    """
    Mixin that adds created_at and updated_at timestamps.

    All models should include this for audit trail.
    """

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )


class TenantMixin(TimestampMixin):
    """
    Mixin that enforces multi-tenancy.

    ALL domain models MUST inherit from this class to ensure tenant isolation.

    Attributes:
        tenant_id: UUID of the tenant (organization) this record belongs to
        created_at: Timestamp when record was created
        updated_at: Timestamp when record was last updated
    """

    tenant_id = Column(UUID(as_uuid=True), nullable=False, index=True)

    @declared_attr
    def __tablename__(cls) -> str:
        """
        Auto-generate table name from class name.

        Converts CamelCase to snake_case.
        Example: UserProfile -> user_profile
        """
        import re

        name = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", cls.__name__)
        return re.sub("([a-z0-9])([A-Z])", r"\1_\2", name).lower()


class BaseModel(Base, TenantMixin):
    """
    Base model for all tenant-aware domain entities.

    Provides:
    - UUID primary key
    - Tenant isolation (tenant_id)
    - Timestamps (created_at, updated_at)
    - Auto-generated table names

    All business domain models should inherit from this class.
    """

    __abstract__ = True

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)

    def to_dict(self) -> dict[str, Any]:
        """
        Convert model instance to dictionary.

        Returns:
            dict: Dictionary representation of the model
        """
        return {
            column.name: getattr(self, column.name) for column in self.__table__.columns
        }
