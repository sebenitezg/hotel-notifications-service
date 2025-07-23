
from uuid import UUID
from sqlalchemy.orm import Session

from src.domain.user_repository import UserRepository
from src.domain.user_entities import User

from .user_sqlmodel_model import UserModel


class UserSQLModelRepository(UserRepository):
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, id: UUID) -> User:
        """Get a user by its ID."""
        return self.session.query(UserModel).filter(UserModel.id == id).first()

    def save(self, user: User) -> None:
        """Add a new user."""
        self.session.add(UserModel.from_entity(user))
        self.session.commit()

    def delete(self, id: UUID) -> None:
        """Remove a user."""
        user = self.get_by_id(id)
        if user:
            self.session.delete(user)
            self.session.commit()

    def update(self, user: User) -> None:
        """Update a user's information."""
        existing_user = self.get_by_id(user.id)
        if existing_user:
            for key, value in user.dict().items():
                setattr(existing_user, key, value)
            self.session.commit()