"""
Item service - Business logic layer for items.

Demonstrates:
- Services are stateless
- Business logic lives here (validation, orchestration)
- Uses repository for data access
- No direct database access
"""

from typing import List
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from src.core.exceptions import ConflictError, NotFoundError
from src.models.item import Item
from src.repositories.item_repository import ItemRepository
from src.schemas.item import ItemCreate, ItemUpdate


class ItemService:
    """
    Service for item business logic.

    Stateless class that orchestrates business operations.
    All methods are static or instance methods with no state.
    """

    def __init__(self, repository: ItemRepository) -> None:
        """
        Initialize service with repository dependency.

        Args:
            repository: Item repository instance
        """
        self.repository = repository

    async def create_item(self, data: ItemCreate) -> Item:
        """
        Create a new item.

        Business rules:
        - Name must be unique within tenant

        Args:
            data: Item creation data

        Returns:
            Item: Created item

        Raises:
            ConflictError: If item with same name already exists
        """
        # Business logic: Check for duplicate name
        existing = await self.repository.find_by_name(data.name)
        if existing:
            raise ConflictError(
                message=f"Item with name '{data.name}' already exists",
                field="name",
            )

        # Create item via repository
        item = await self.repository.create(
            name=data.name,
            description=data.description,
        )

        return item

    async def get_item(self, item_id: UUID) -> Item:
        """
        Get item by ID.

        Args:
            item_id: Item ID

        Returns:
            Item: Item instance

        Raises:
            NotFoundError: If item not found
        """
        return await self.repository.get_by_id_or_raise(item_id)

    async def list_items(self, skip: int = 0, limit: int = 100) -> tuple[List[Item], int]:
        """
        List all items with pagination.

        Args:
            skip: Number of items to skip
            limit: Maximum number of items to return

        Returns:
            tuple: (List of items, total count)
        """
        items = await self.repository.get_all(skip=skip, limit=limit, order_by="created_at")
        total = await self.repository.count()
        return items, total

    async def update_item(self, item_id: UUID, data: ItemUpdate) -> Item:
        """
        Update an item.

        Business rules:
        - If name is changed, new name must be unique within tenant

        Args:
            item_id: Item ID
            data: Update data

        Returns:
            Item: Updated item

        Raises:
            NotFoundError: If item not found
            ConflictError: If new name already exists
        """
        # Get existing item
        item = await self.repository.get_by_id_or_raise(item_id)

        # Business logic: If name is changing, check for duplicates
        if data.name and data.name != item.name:
            existing = await self.repository.find_by_name(data.name)
            if existing:
                raise ConflictError(
                    message=f"Item with name '{data.name}' already exists",
                    field="name",
                )

        # Build update dict (only include provided fields)
        update_data = {}
        if data.name is not None:
            update_data["name"] = data.name
        if data.description is not None:
            update_data["description"] = data.description

        # Update via repository
        updated_item = await self.repository.update(item_id, **update_data)
        return updated_item

    async def delete_item(self, item_id: UUID) -> None:
        """
        Delete an item.

        Args:
            item_id: Item ID

        Raises:
            NotFoundError: If item not found
        """
        await self.repository.delete(item_id)

    async def search_items(self, query: str, skip: int = 0, limit: int = 100) -> List[Item]:
        """
        Search items by name.

        Args:
            query: Search query
            skip: Number of results to skip
            limit: Maximum number of results

        Returns:
            List[Item]: Matching items
        """
        return await self.repository.search(query=query, skip=skip, limit=limit)
