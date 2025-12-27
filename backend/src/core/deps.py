"""
Dependency injection utilities for FastAPI.

This module provides dependencies for:
- Database sessions
- Current user/tenant context
- Repository instances
- Service instances
"""

from typing import Optional
from uuid import UUID

from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_db


async def get_current_tenant_id(
    x_tenant_id: Optional[str] = Header(None, description="Tenant ID header")
) -> UUID:
    """
    Extract tenant_id from request header.

    For MVP, we'll use a header-based approach. In production, this would
    be extracted from the JWT token after authentication.

    Args:
        x_tenant_id: Tenant ID from X-Tenant-ID header

    Returns:
        UUID: Tenant ID

    Raises:
        HTTPException: If tenant ID is missing or invalid
    """
    if not x_tenant_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="X-Tenant-ID header is required",
        )

    try:
        return UUID(x_tenant_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid tenant ID format",
        )


# Type alias for dependency
DbDependency = Depends(get_db)
TenantIdDependency = Depends(get_current_tenant_id)
