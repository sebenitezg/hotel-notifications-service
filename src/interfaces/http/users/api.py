from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get("/")
async def get_users():
    """
    Get a list of users.
    """
    # Placeholder for actual implementation
    return [
        {"user_id": "1", "name": "John Doe"},
        {"user_id": "2", "name": "Jane Smith"},
    ]
