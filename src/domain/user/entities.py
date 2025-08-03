
from src.infrastructure.entities.base_entities import BaseEntity


class User(BaseEntity):
    name: str
    last_name: str
    email: str
    country_code: str
    phone_number: str
