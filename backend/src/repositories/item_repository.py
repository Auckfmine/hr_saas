"""
Item repository - Data access layer for items.

Demonstrates:
- Extends BaseRepository
- Tenant isolation automatically enforced
- Clean separation from business logic
"""

from typing import List, Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.item import Item
from src.repositories.base import BaseRepository


class ItemRepository(BaseRepository[Item]):
    """
    Repository for Item data access.

    Inherits all CRUD operations from BaseRepository with tenant isolation.
    Add custom query methods here as needed.
    """

    def __init__(self, session: AsyncSession, tenant_id: UUID) -> None:
        super().__init__(session=session, model=Item, tenant_id=tenant_id)

    async def find_by_name(self, name: str) -> Optional[Item]:
        """
        Find item by name (tenant-scoped).

        Args:
            name: Item name to search for

        Returns:
            Optional[Item]: Item if found, None otherwise
        """
        stmt = select(Item).where(Item.name == name, Item.tenant_id == self.tenant_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def search(self, query: str, skip: int = 0, limit: int = 100) -> List[Item]:
        """
        Search items by name (case-insensitive, tenant-scoped).

        Args:
            query: Search query
            skip: Number of results to skip
            limit: Maximum number of results

        Returns:
            List[Item]: List of matching items
        """
        stmt = (
            select(Item)
            .where(Item.name.ilike(f"%{query}%"), Item.tenant_id == self.tenant_id)
            .offset(skip)
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
