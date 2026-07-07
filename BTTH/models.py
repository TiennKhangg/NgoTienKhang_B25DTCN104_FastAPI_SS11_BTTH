from sqlalchemy import Column, Integer, String
from database import Base

class parking_models(Base):
    __tablename__ = "parking_slots"
    id = Column(Integer, primary_key=True, autoincrement=True)
    slot_code = Column(String(50), nullable=True, unique=True)
    zone_name = Column(String(50), nullable=True)
    max_weight = Column(Integer, nullable=True)
    is_available = Column(Integer, default=1)
