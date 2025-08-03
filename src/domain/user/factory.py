from uuid import uuid4
from datetime import datetime, timezone
from .entities import User


class UserFactory:
    @staticmethod
    def create(
        name: str, 
        last_name: str, 
        email: str, 
        country_code: str,
        phone_number: str,
    ) -> User:
        now = datetime.now(tz=timezone.utc)
        return User(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            name=name,
            last_name=last_name,
            email=email,
            country_code=country_code,
            phone_number=phone_number,
        )
