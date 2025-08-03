from uuid import UUID
from datetime import datetime

from src.infrastructure.entities.base_entities import BaseEntity


class Device(BaseEntity):
    user_id: UUID
    device_type: str
    device_token: str
    last_logged_in_at: datetime
    created_at: datetime
    updated_at: datetime
