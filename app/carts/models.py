
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Integer, DateTime, text, Float, ForeignKey

from app.products.models import Product
from app.utils.my_mixins import TimeStampMixin
from app.core.database import Base



class CartItem(TimeStampMixin, Base):
    __tablename__ = "cart_items"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        nullable=False,
        index=True
    )
    
    cart_id: Mapped[int] = mapped_column(
        ForeignKey('carts.id', ondelete='CASCADE'),
        nullable=False
    )
    
    product_id: Mapped[int] = mapped_column(
        ForeignKey('products.id', ondelete='CASCADE'),
        nullable=False
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text('1'),
        default=1
    )
    
    # Relations:
    cart: Mapped['Cart'] = relationship('Cart', back_populates='items')
    product: Mapped['Product'] = relationship('Product', back_populates='cart_items')





class Cart(TimeStampMixin, Base):
    __tablename__ = "carts"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        nullable=False
    )
    
    user_id: Mapped[int] = mapped_column(
        ForeignKey('users.id', ondelete='CASCADE'),
        nullable=False
    )
    
    
    # Relations:    
    items: Mapped[list['CartItem']] = relationship(
        'CartItem', back_populates='cart', cascade='all, delete-orphan'
    )