"""
Items API router - HTTP request/response handling only.

Demonstrates:
- Routers contain NO business logic
- Only handles HTTP concerns (request/response, validation, status codes)
- Uses dependency injection for services
- Proper error handling with HTTP exceptions
"""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.deps import get_current_tenant_id, get_db
from src.core.exceptions import ConflictError, NotFoundError
from src.repositories.item_repository import ItemRepository
from src.schemas.common import PaginatedResponse, PaginationParams, SuccessResponse
from src.schemas.item import ItemCreate, ItemResponse, ItemUpdate
from src.services.item_service import ItemService

router = APIRouter(prefix="/items", tags=["items"])


def get_item_service(
    db: AsyncSession = Depends(get_db),
    tenant_id: UUID = Depends(get_current_tenant_id),
) -> ItemService:
    """
    Dependency that provides ItemService instance.

    Demonstrates dependency injection pattern:
    - Creates repository with session and tenant_id
    - Creates service with repository
    - Service is request-scoped and stateless
    """
    repository = ItemRepository(session=db, tenant_id=tenant_id)
    return ItemService(repository=repository)


@router.post(
    "",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new item",
)
async def create_item(
    data: ItemCreate,
    service: ItemService = Depends(get_item_service),
) -> ItemResponse:
    """
    Create a new item.

    - **name**: Item name (required, unique within tenant)
    - **description**: Item description (optional)

    Returns the created item with ID, tenant_id, and timestamps.
    """
    try:
        item = await service.create_item(data)
        return ItemResponse.model_validate(item)
    except ConflictError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=e.message,
        )


@router.get(
    "",
    response_model=PaginatedResponse[ItemResponse],
    summary="List all items",
)
async def list_items(
    pagination: PaginationParams = Depends(),
    service: ItemService = Depends(get_item_service),
) -> PaginatedResponse[ItemResponse]:
    """
    List all items for the current tenant with pagination.

    - **skip**: Number of items to skip (default: 0)
    - **limit**: Maximum number of items to return (default: 100, max: 100)

    Returns paginated list of items with total count.
    """
    items, total = await service.list_items(skip=pagination.skip, limit=pagination.limit)
    return PaginatedResponse.create(
        data=[ItemResponse.model_validate(item) for item in items],
        total=total,
        skip=pagination.skip,
        limit=pagination.limit,
    )


@router.get(
    "/search",
    response_model=List[ItemResponse],
    summary="Search items by name",
)
async def search_items(
    q: str = Query(..., min_length=1, description="Search query"),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    service: ItemService = Depends(get_item_service),
) -> List[ItemResponse]:
    """
    Search items by name (case-insensitive).

    - **q**: Search query (required)
    - **skip**: Number of results to skip (default: 0)
    - **limit**: Maximum results (default: 100)

    Returns list of matching items.
    """
    items = await service.search_items(query=q, skip=skip, limit=limit)
    return [ItemResponse.model_validate(item) for item in items]


@router.get(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Get item by ID",
)
async def get_item(
    item_id: UUID,
    service: ItemService = Depends(get_item_service),
) -> ItemResponse:
    """
    Get a single item by ID.

    Returns 404 if item not found or belongs to different tenant.
    """
    try:
        item = await service.get_item(item_id)
        return ItemResponse.model_validate(item)
    except NotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )


@router.patch(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Update an item",
)
async def update_item(
    item_id: UUID,
    data: ItemUpdate,
    service: ItemService = Depends(get_item_service),
) -> ItemResponse:
    """
    Update an item (partial update).

    - **name**: New name (optional)
    - **description**: New description (optional)

    Returns the updated item.
    """
    try:
        item = await service.update_item(item_id, data)
        return ItemResponse.model_validate(item)
    except NotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )
    except ConflictError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=e.message,
        )


@router.delete(
    "/{item_id}",
    response_model=SuccessResponse,
    summary="Delete an item",
)
async def delete_item(
    item_id: UUID,
    service: ItemService = Depends(get_item_service),
) -> SuccessResponse:
    """
    Delete an item by ID.

    Returns 404 if item not found.
    """
    try:
        await service.delete_item(item_id)
        return SuccessResponse(message=f"Item {item_id} deleted successfully")
    except NotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )
