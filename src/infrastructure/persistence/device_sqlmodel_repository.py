from uuid import UUID

from src.domain.device_entities import Device


class DeviceRepository:
    def get_by_id(self, id: UUID) -> Device:
        """Get a device by its ID."""
        

    def save(self, device: Device) -> None:
        """Add a new device for a user."""
        pass

    def delete(self, id: UUID) -> None:
        """Remove a device for a user."""
        pass

    def get_by_user_id(self, user_id: UUID) -> list[Device]:
        """Get all devices associated with a user."""
        pass

    def update(self, device: Device) -> None:
        """Update a device's information."""
        pass