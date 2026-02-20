from sqlalchemy.orm import Session
from app.db.models import User
from app.core.security import hash_password

class UserService:

    @staticmethod
    def create_user(db: Session, username: str, email: str, password: str):
        user = User(
            username=username,
            email=email,
            hashed_password=hash_password(password)
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def get_user_by_username(db: Session, username: str):
        return db.query(User).filter(User.username == username).first()
