from fastapi import APIRouter

router = APIRouter(tags=["notifications"])


@router.get("/users/{user_id}/configuration")
async def get_user_notification_configuration(user_id: str):
    """
    Get the notification configuration for a user.
    """
    # Placeholder for actual implementation
    return {"user_id": user_id, "notifications_enabled": True}


@router.post("/users/{user_id}/configuration")
async def update_user_notification_configuration(user_id: str, configuration: dict):
    """
    Update the notification configuration for a user.
    """
    # Placeholder for actual implementation
    return {"user_id": user_id, "configuration": configuration}
