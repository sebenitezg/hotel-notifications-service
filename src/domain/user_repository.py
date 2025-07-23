from abc import ABC, abstractmethod
from .user_entities import User
from uuid import UUID

class UserRepository(ABC):
    @abstractmethod
    def get_by_id(self, id: UUID) -> User:
        """Get a user by its ID."""
        pass

    @abstractmethod
    def save(self, user: User) -> None:
        """Add a new user."""
        pass

    @abstractmethod
    def delete(self, id: UUID) -> None:
        """Remove a user."""
        pass

    @abstractmethod
    def update(self, user: User) -> None:
        """Update a user's information."""
        pass
