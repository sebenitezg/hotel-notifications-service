from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # FastAPI configuration
    APP_DEBUG: bool = True
    APP_ENV: str = "dev"
    APP_VERSION: str = "0.1.0"
    APP_NAME: str = "Hotel Notifications Service"

    # OpenAPI configuration
    OPENAPI_DOCS_PATH: str = "/docs"
    OPENAPI_PATH: str = "/openapi.json"

    # HTTP server configuration
    HTTP_APP_PREFIX: str = "/api/v1/notifications"
    HTTP_HOST: str = ":"
    HTTP_PORT: int = 3002

    # Database configuration
    DATABASE_NAME: str
    DATABASE_USER: str
    DATABASE_PASSWORD: str
    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_LOG_QUERIES: bool

    def get_fastapi_settings(self) -> dict[str, str]:
        return {
            "debug": True,
            "title": self.APP_NAME,
            "version": self.APP_VERSION,
            "docs_url": f"{self.HTTP_APP_PREFIX}{self.OPENAPI_DOCS_PATH}",
            "openapi_url": f"{self.HTTP_APP_PREFIX}{self.OPENAPI_PATH}",
        }


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
