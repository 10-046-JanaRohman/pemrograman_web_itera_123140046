from sqlalchemy import ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base


class Category(Base):
    """Kelompok bahan belajar mahasiswa."""

    __tablename__ = "p7_categories"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    description: Mapped[str | None] = mapped_column(Text)
    resources: Mapped[list["Resource"]] = relationship(back_populates="category")


class Resource(Base):
    """Bahan belajar yang dimiliki sebuah kategori."""

    __tablename__ = "p7_resources"
    __table_args__ = (UniqueConstraint("title", "category_id"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    url: Mapped[str] = mapped_column(Text, nullable=False)
    notes: Mapped[str | None] = mapped_column(Text)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("p7_categories.id", ondelete="RESTRICT"), nullable=False
    )
    category: Mapped[Category] = relationship(back_populates="resources")

