from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import Text, ForeignKey, DateTime, Table, Column, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


if TYPE_CHECKING:
    from app.models.user import User


page_links = Table(
    "page_links",
    Base.metadata,
    Column("from_page_id", Integer, ForeignKey("pages.id"), primary_key=True),
    Column("to_page_id", Integer, ForeignKey("pages.id"), primary_key=True),
)


page_tags = Table(
    "page_tags",
    Base.metadata,
    Column("page_id", Integer, ForeignKey("pages.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True),
)


class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True, auto_increment=True, index=True)
    name: Mapped[str] = mapped_column(
        unique=True, index=True, nullable=False, max_length=255
    )

    def __repr__(self):
        return f"<Tag(id={self.id}, name='{self.name}')>"


class Page(Base):
    __tablename__ = "pages"

    id: Mapped[int] = mapped_column(primary_key=True, auto_increment=True, index=True)
    title: Mapped[str] = mapped_column(
        unique=True, index=True, nullable=False, max_length=255
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now, nullable=False
    )

    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    author: Mapped["User"] = relationship("User", back_populates="posts")

    links_to: Mapped[list["Page"]] = relationship(
        "Page",
        secondary=page_links,
        primaryjoin=id == page_links.c.from_page_id,
        secondaryjoin=id == page_links.c.to_page_id,
        backref="linked_from",
    )

    tags: Mapped[list["Tag"]] = relationship(
        "Tag", secondary=page_tags, backref="pages"
    )

    def __repr__(self):
        return f"<Page(id={self.id}, title='{self.title}')>"
