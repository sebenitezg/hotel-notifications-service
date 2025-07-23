from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class Device(BaseModel):
    id: UUID
    user_id: UUID
    device_type: str
    device_token: str
    last_logged_in_at: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True