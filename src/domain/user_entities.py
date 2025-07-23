from uuid import UUID
from datetime import datetime
from pydantic import BaseModel


class User(BaseModel):
    id: UUID
    name: str
    last_name: str
    email: str
    country_code: str
    phone_number: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
