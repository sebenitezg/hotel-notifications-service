
from src.domain.user.entities import User

class UserAppService:
    def __init__(self, repository):
        repository

    def create_user(self, user: User) -> User:
        pass