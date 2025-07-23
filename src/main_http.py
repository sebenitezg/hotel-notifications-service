
from fastapi import FastAPI
from src.interfaces.http.notifications.api import router as device_router
from src.config import settings


def create_application():
    http_app = FastAPI(**settings.get_fastapi_settings())

    # Include Routers
    http_app.include_router(device_router, prefix=settings.HTTP_APP_PREFIX)

    return http_app


app = create_application()
