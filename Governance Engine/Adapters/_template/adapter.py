"""Provider-neutral scaffold for external engineering/service integrations.

Copy this file into Adapters/<service-id>/ and implement only capabilities
supported by that service's documented API. This scaffold performs no network
requests and is not a connected adapter.
"""
from __future__ import annotations

from typing import Any, Protocol


class ExternalServiceAdapter(Protocol):
    """Common integration surface; unsupported operations must be explicit."""

    def validate_connection(self) -> dict[str, Any]:
        """Make a harmless authenticated check and return evidence."""
        ...

    def discover_capabilities(self) -> dict[str, Any]:
        """Return service-supported operations and API/version information."""
        ...

    def list_projects(self, **filters: Any) -> dict[str, Any]:
        """List projects/teams/workspaces where the service supports them."""
        ...

    def get_work_items(self, **filters: Any) -> dict[str, Any]:
        """Read work items, issues, tickets, or equivalent resources."""
        ...

    def create_work_item(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a resource only when authorized by the task scope."""
        ...

    def update_work_item(
        self, resource_id: str, payload: dict[str, Any]
    ) -> dict[str, Any]:
        """Update a resource only when authorized by the task scope."""
        ...

    def link_work_items(
        self, source_id: str, target_id: str, relationship: str
    ) -> dict[str, Any]:
        """Link resources when the service supports that relationship."""
        ...


class AdapterNotImplementedError(NotImplementedError):
    """Raised when a service does not support a template operation."""
