"""
Item model - Example domain model for architecture demonstration.

This is a simple, non-business model to demonstrate the architectural pattern.
"""

from sqlalchemy import Column, String, Text

from src.models.base import BaseModel


class Item(BaseModel):
    """
    Example domain model.

    Demonstrates:
    - Inherits from BaseModel (gets id, tenant_id, timestamps)
    - Automatic table name generation
    - Tenant isolation enforced
    """

    __tablename__ = "item"

    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
