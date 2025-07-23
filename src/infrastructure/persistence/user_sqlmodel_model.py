from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field
from datetime import datetime

from src.domain.user_entities import User

class UserModel(SQLModel, table=True):
    id: UUID = Field(default=uuid4(), primary_key=True, index=True)
    name: str
    last_name: str
    email: str
    country_code: str | None = None
    phone_number: str | None = None
    created_at: datetime
    updated_at: datetime

    @staticmethod
    def from_entity(user: User) -> "UserModel":
        return UserModel(
            id=user.id,
            name=user.name,
            last_name=user.last_name,
            email=user.email,
            country_code=user.country_code,
            phone_number=user.phone_number,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    def to_entity(self) -> User:
        return User(
            id=self.id,
            name=self.name,
            last_name=self.last_name,
            email=self.email,
            country_code=self.country_code,
            phone_number=self.phone_number,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
