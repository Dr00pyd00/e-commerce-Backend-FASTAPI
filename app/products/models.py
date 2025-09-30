
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Integer, DateTime, text, Float


from app.utils.my_mixins import TimeStampMixin
from app.core.database import Base



class Product(TimeStampMixin, Base):
    
    __tablename__ = 'products'
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        nullable=False
    )
    
    name: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
        index=True,
        unique=True
    )
    
    description: Mapped[str] = mapped_column(
        String(3000),
        nullable=True,
    )
    
    price: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )
    
    stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default=text('0')
    )