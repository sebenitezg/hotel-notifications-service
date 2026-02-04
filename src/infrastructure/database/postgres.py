from typing import Iterator
from sqlmodel import Session, create_engine

from src.config import settings

__POSTGRES_URL = (
    f"postgresql://"
    f"{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}"
    f"@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}"
    f"/{settings.DATABASE_NAME}"
)

__engine = create_engine(__POSTGRES_URL, echo=settings.DATABASE_LOG_QUERIES)


def get_session() -> Iterator[Session]:
    with Session(__engine) as session:
        yield session
c