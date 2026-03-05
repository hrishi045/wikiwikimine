from typing import List, TYPE_CHECKING
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.db.base import Base

if TYPE_CHECKING:
    from app.models.page import Page


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, auto_increment=True, index=True)
    username: Mapped[str] = mapped_column(
        unique=True, index=True, nullable=False, max_length=255
    )
    password_hash: Mapped[str] = mapped_column(nullable=False, max_length=255)

    posts: Mapped[List["Page"]] = relationship("Page", back_populates="author")

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"
