from sqlalchemy import Column, Integer, String, Numeric, DateTime, func
from .database import Base


class Advertisement(Base):
    __tablename__ = 'advertisements'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(300), nullable=False)
    description = Column(String(5000), nullable=True)
    price = Column(Numeric(12, 2), nullable=False)
    author = Column(String(200), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'price': float(self.price) if self.price is not None else None,
            'author': self.author,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }
