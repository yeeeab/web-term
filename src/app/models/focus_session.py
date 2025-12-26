from sqlalchemy import Integer, String, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from app.db.base import Base


class FocusSession(Base):
    __tablename__ = "focus_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    routine_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("routines.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # STARTED/STOPPED (간단히 문자열)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="STARTED")

    started_at: Mapped[datetime] = mapped_column(nullable=False)
    ended_at: Mapped[datetime | None] = mapped_column(nullable=True)

    # 집중도(1~5) 같은 값: stop할 때 기록
    focus_score: Mapped[int | None] = mapped_column(Integer, nullable=True)

    note: Mapped[str | None] = mapped_column(String(500), nullable=True)

    created_at: Mapped[datetime] = mapped_column(nullable=False)

    user = relationship("User", backref="focus_sessions")
    routine = relationship("Routine", backref="sessions")


Index("ix_focus_sessions_user_started", FocusSession.user_id, FocusSession.started_at)
Index("ix_focus_sessions_user_routine", FocusSession.user_id, FocusSession.routine_id)
