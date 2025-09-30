from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Integer, DateTime, func


class TimeStampMixin:
    """
    Mixins for time stamping.
        - created_at (datetime)
        - updated_at (datetime)
    
    """
    
    created_at = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )
    
    updated_at = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )