"""
Custom exception classes for the application.

This module defines:
- Base exception classes
- Domain exceptions (business logic violations)
- Infrastructure exceptions (database, network, etc.)
- HTTP exception mappings
"""

from typing import Any, Dict, Optional


class AppException(Exception):
    """Base exception for all application exceptions."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        self.message = message
        self.details = details or {}
        super().__init__(self.message)


# Domain Exceptions (Business Logic Violations)


class DomainException(AppException):
    """Base class for domain/business logic exceptions."""

    pass


class NotFoundError(DomainException):
    """Resource not found."""

    def __init__(self, resource: str, identifier: Any) -> None:
        super().__init__(
            message=f"{resource} not found",
            details={"resource": resource, "identifier": str(identifier)},
        )


class ValidationError(DomainException):
    """Business validation failed."""

    def __init__(self, message: str, field: Optional[str] = None) -> None:
        details = {"field": field} if field else {}
        super().__init__(message=message, details=details)


class PermissionDeniedError(DomainException):
    """User does not have permission to perform this action."""

    def __init__(self, action: str, resource: Optional[str] = None) -> None:
        message = f"Permission denied for action: {action}"
        if resource:
            message += f" on resource: {resource}"
        super().__init__(message=message, details={"action": action, "resource": resource})


class ConflictError(DomainException):
    """Resource conflict (e.g., duplicate entry)."""

    def __init__(self, message: str, field: Optional[str] = None) -> None:
        details = {"field": field} if field else {}
        super().__init__(message=message, details=details)


class TenantIsolationError(DomainException):
    """Attempted to access resource from different tenant."""

    def __init__(self, resource: str) -> None:
        super().__init__(
            message=f"Tenant isolation violation for {resource}",
            details={"resource": resource},
        )


# Infrastructure Exceptions


class InfrastructureException(AppException):
    """Base class for infrastructure exceptions."""

    pass


class DatabaseError(InfrastructureException):
    """Database operation failed."""

    pass


class ExternalServiceError(InfrastructureException):
    """External service (API, etc.) failed."""

    pass
