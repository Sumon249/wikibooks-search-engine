from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from .base import Base


class Frontier(Base):
    __tablename__ = "url_frontier"

    id: Mapped[int] = mapped_column(primary_key=True)
    url: Mapped[str] = mapped_column(unique=True, nullable=False)
    normalized_url: Mapped[str] = mapped_column(unique=True, nullable=False)
    depth: Mapped[int] = mapped_column()
