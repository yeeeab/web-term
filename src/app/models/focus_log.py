from sqlalchemy import Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.db.base import Base

class FocusLog(Base):
    __tablename__ = "focus_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"), index=True)
    focus_score: Mapped[int] = mapped_column(Integer)  # 1~10
    logged_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
