from abc import ABC, abstractmethod
from .device_entities import Device
from uuid import UUID

class DeviceRepository(ABC):
    @abstractmethod
    def get_by_id(self, id: UUID) -> Device:
        """Get a device by its ID."""
        pass

    @abstractmethod
    def save(self, device: Device) -> None:
        """Add a new device for a user."""
        pass

    @abstractmethod
    def delete(self, id: UUID) -> None:
        """Remove a device for a user."""
        pass

    @abstractmethod
    def get_by_user_id(self, user_id: UUID) -> list[Device]:
        """Get all devices associated with a user."""
        pass

    @abstractmethod
    def update(self, device: Device) -> None:
        """Update a device's information."""
        pass
