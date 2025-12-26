from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.base import Base
from app.models import User
from app.core.security import hash_password
from app.models.user import UserRole

def init_db():
    engine = create_engine(settings.database_url, echo=True)

    # 테이블 생성
    Base.metadata.create_all(engine)

    # 관리자 계정 생성
    with Session(engine) as db:
        exists = db.query(User).filter(User.email == "admin@tracker.com").first()
        if not exists:
            admin = User(
                email="admin@tracker.com",
                password_hash=hash_password("Admin1234"),
                role=UserRole.ADMIN,
            )
            db.add(admin)
            db.commit()
            print("✅ Admin user created")

if __name__ == "__main__":
    init_db()
