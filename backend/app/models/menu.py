from decimal import Decimal
from sqlalchemy import Boolean, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
class MenuItem(Base):
    __tablename__ = "menu_items"
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    name: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
        unique=True
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )
    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )
    category: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )
    image_url: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )
    available: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )