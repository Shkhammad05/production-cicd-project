from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Item(Base):
    """
    SQLAlchemy Object-Relational Mapping (ORM) Entity representing the 'items' database table.
    """
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)