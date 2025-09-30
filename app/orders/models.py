
from app.core.database import Base
from app.orders.utils import OrderStatus
from app.utils.my_mixins import TimeStampMixin

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, text, Float, Enum



#==== Order Item ====#
 
class OrderItem(TimeStampMixin, Base):
    
    __tablename__ = 'order_items'
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    order_id: Mapped[int] = mapped_column(
        ForeignKey('orders.id', ondelete='CASCADE'),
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
    
    price: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )
    
    order: Mapped['Order'] = relationship('Order', back_populates='order_items')



#==== Order ====#

class Order(TimeStampMixin, Base):
    
    __tablename__ = 'orders'
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    user_id: Mapped[int] = mapped_column(
        ForeignKey('users.id', ondelete='CASCADE'),
        nullable=False
    )
    
    total_price: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0,
        server_default=text('0')
    )
    
    status: Mapped[str] = mapped_column(
        Enum(OrderStatus),
        nullable=False,
        default=OrderStatus.PENDING
    )
    
    order_items: Mapped[list['OrderItem']] = relationship('OrderItem', back_populates='order', cascade='all, delete-orphan')
    
    
   