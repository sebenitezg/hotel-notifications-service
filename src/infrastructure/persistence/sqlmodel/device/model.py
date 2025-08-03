from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime


class Device(SQLModel):
    id: UUID = Field(default=uuid4(), primary_key=True, index=True)
    user_id: UUID = Field(default=uuid4(), foreign_key="users.id", index=True)
    device_type: str
    device_token: str
    last_logged_in_at: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
