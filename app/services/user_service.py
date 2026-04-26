from sqlmodel import Session, select
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, UserRead
class UserService:

    def __init__(self, session: Session):
        self._db = session

    def create_user(self, user_data: UserCreate) -> User:
        user = User(**user_data.model_dump())
        self._db.add(user)
        self._db.commit()
        self._db.refresh(user)
        return user
    
    def get_user(self, user_id: int) -> User | None:
        return self._db.get(User, user_id)
    
    def get_users(self) -> list[User]:
        return self._db.exec(select(User)).all()
    
    def update_user(self, user_id: int, user_data: UserUpdate) -> User | None:
        user = self.get_user(user_id)
        if not user:
            return None
        for key, value in user_data.model_dump(exclude_unset=True).items():
            setattr(user, key, value)
        self._db.add(user)
        self._db.commit()
        self._db.refresh(user)
        return user
    
    def delete_user(self, user_id: int) -> bool:
        user = self.get_user(user_id)
        if not user:
            return False
        self._db.delete(user)
        self._db.commit()
        return True