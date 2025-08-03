from abc import ABC, abstractmethod
from .entities import Notification
from uuid import UUID

class NotificationRepository(ABC):
    @abstractmethod
    def get_by_id(self, id: UUID) -> Notification:
        """Get a device by its ID."""
        pass

    @abstractmethod
    def save(self, notification: Notification) -> None:
        """Add a new notification for a user."""
        pass

    @abstractmethod
    def delete(self, id: UUID) -> None:
        """Remove a notification for a user."""
        pass

    @abstractmethod
    def get_by_user_id(self, user_id: UUID) -> list[Notification]:
        """Get all notifications associated with a user."""
        pass

    @abstractmethod
    def update(self, notification: Notification) -> None:
        """Update a notification's information."""
        pass