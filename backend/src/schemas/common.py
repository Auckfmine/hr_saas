"""
Common schemas used across the application.

Includes pagination, error responses, and other shared schemas.
"""

from typing import Any, Generic, List, Optional, TypeVar

from pydantic import BaseModel, Field

DataT = TypeVar("DataT")


class PaginationParams(BaseModel):
    """
    Standard pagination parameters.

    Use as query parameter dependency in FastAPI routes.
    """

    skip: int = Field(default=0, ge=0, description="Number of items to skip")
    limit: int = Field(default=100, ge=1, le=100, description="Maximum number of items to return")


class PaginatedResponse(BaseModel, Generic[DataT]):
    """
    Standard paginated response structure.

    Type Parameters:
        DataT: Type of items in the data list

    Attributes:
        data: List of items
        total: Total number of items available
        skip: Number of items skipped
        limit: Maximum items returned
    """

    data: List[DataT]
    total: int
    skip: int
    limit: int
    has_more: bool

    @classmethod
    def create(
        cls, data: List[DataT], total: int, skip: int, limit: int
    ) -> "PaginatedResponse[DataT]":
        """
        Create a paginated response.

        Args:
            data: List of items for current page
            total: Total number of items available
            skip: Number of items skipped
            limit: Maximum items per page

        Returns:
            PaginatedResponse: Paginated response object
        """
        return cls(
            data=data,
            total=total,
            skip=skip,
            limit=limit,
            has_more=(skip + len(data)) < total,
        )


class ErrorDetail(BaseModel):
    """Error detail structure."""

    field: Optional[str] = None
    message: str
    code: Optional[str] = None


class ErrorResponse(BaseModel):
    """
    Standard error response structure.

    Attributes:
        error: Error message
        details: Additional error details (field-specific errors, etc.)
    """

    error: str
    details: Optional[dict[str, Any]] = None


class SuccessResponse(BaseModel):
    """
    Standard success response structure.

    Attributes:
        message: Success message
        data: Optional response data
    """

    message: str
    data: Optional[dict[str, Any]] = None
