from sqlalchemy.orm import Session
from schema import UserCreate
from models import User
from security import get_password_hash

def create_user(db: Session, user: UserCreate):

    hashed_password = get_password_hash(user.password)

    user = User(
        username = user.username,
        email = user.email,
        password = hashed_password
    )

    db.add(user)
    db.commit()

    return user