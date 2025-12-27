"""
Base repository with tenant isolation.

ALL repositories MUST inherit from BaseRepository to enforce tenant isolation.
This is a critical architectural invariant - no repository should bypass tenant filtering.
"""

from typing import Generic, List, Optional, Type, TypeVar
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.exceptions import NotFoundError, TenantIsolationError
from src.models.base import BaseModel

ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository(Generic[ModelType]):
    """
    Base repository for all data access operations.

    Enforces tenant isolation at the query level - ALL queries automatically
    filter by tenant_id. This is non-negotiable for data security.

    Type Parameters:
        ModelType: The SQLAlchemy model class

    Args:
        session: Database session
        tenant_id: UUID of the current tenant (required for all operations)
    """

    def __init__(self, session: AsyncSession, model: Type[ModelType], tenant_id: UUID) -> None:
        self.session = session
        self.model = model
        self.tenant_id = tenant_id

    async def create(self, **kwargs: any) -> ModelType:
        """
        Create a new record.

        Automatically sets tenant_id to prevent tenant isolation violations.

        Args:
            **kwargs: Model fields

        Returns:
            ModelType: Created instance

        Raises:
            TenantIsolationError: If tenant_id is provided and doesn't match
        """
        # Prevent tenant_id override
        if "tenant_id" in kwargs and kwargs["tenant_id"] != self.tenant_id:
            raise TenantIsolationError(resource=self.model.__name__)

        # Force correct tenant_id
        kwargs["tenant_id"] = self.tenant_id

        instance = self.model(**kwargs)
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def get_by_id(self, id: UUID) -> Optional[ModelType]:
        """
        Get a single record by ID (tenant-filtered).

        Args:
            id: Record ID

        Returns:
            Optional[ModelType]: Model instance or None if not found
        """
        stmt = select(self.model).where(
            self.model.id == id, self.model.tenant_id == self.tenant_id
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_id_or_raise(self, id: UUID) -> ModelType:
        """
        Get a single record by ID or raise NotFoundError.

        Args:
            id: Record ID

        Returns:
            ModelType: Model instance

        Raises:
            NotFoundError: If record not found or belongs to different tenant
        """
        instance = await self.get_by_id(id)
        if not instance:
            raise NotFoundError(resource=self.model.__name__, identifier=id)
        return instance

    async def get_all(
        self, skip: int = 0, limit: int = 100, order_by: Optional[str] = None
    ) -> List[ModelType]:
        """
        Get all records (tenant-filtered, paginated).

        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            order_by: Column name to order by (optional)

        Returns:
            List[ModelType]: List of model instances
        """
        stmt = select(self.model).where(self.model.tenant_id == self.tenant_id)

        if order_by:
            stmt = stmt.order_by(getattr(self.model, order_by))

        stmt = stmt.offset(skip).limit(limit)

        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, id: UUID, **kwargs: any) -> ModelType:
        """
        Update a record by ID (tenant-filtered).

        Args:
            id: Record ID
            **kwargs: Fields to update

        Returns:
            ModelType: Updated instance

        Raises:
            NotFoundError: If record not found
            TenantIsolationError: If attempting to change tenant_id
        """
        instance = await self.get_by_id_or_raise(id)

        # Prevent tenant_id change
        if "tenant_id" in kwargs and kwargs["tenant_id"] != self.tenant_id:
            raise TenantIsolationError(resource=self.model.__name__)

        # Update fields
        for key, value in kwargs.items():
            if key != "tenant_id":  # Never allow tenant_id change
                setattr(instance, key, value)

        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def delete(self, id: UUID) -> None:
        """
        Delete a record by ID (tenant-filtered).

        Args:
            id: Record ID

        Raises:
            NotFoundError: If record not found
        """
        instance = await self.get_by_id_or_raise(id)
        await self.session.delete(instance)
        await self.session.flush()

    async def count(self) -> int:
        """
        Count all records for this tenant.

        Returns:
            int: Total count
        """
        from sqlalchemy import func

        stmt = select(func.count()).select_from(self.model).where(
            self.model.tenant_id == self.tenant_id
        )
        result = await self.session.execute(stmt)
        return result.scalar_one()
