
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Integer, DateTime, text


from app.utils.my_mixins import TimeStampMixin
from app.core.database import Base
from app.users.constants import UserRoles


class User(TimeStampMixin, Base):
    
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        nullable=False
    )
    
    email: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        index=True,
        unique=True
    )
    
    username: Mapped[str] = mapped_column(
        String(200),
        nullable=True,
        index=True,
        unique=True
    )
    
    phone_number: Mapped[str] = mapped_column(
        String(20),
        nullable=True,
        index=True
    )
    
    password: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
        
    )
    
    role: Mapped[str] = mapped_column(
        String(20),
        default=UserRoles.USER,
        server_default= text(f"'{UserRoles.USER}'"),
        nullable=False
    )
    