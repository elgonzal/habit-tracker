from sqlalchemy import Column, Integer, String
from app.database.connection import Base

class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    frequency = Column(String, nullable=False)
    target_minutes = Column(Integer, nullable=False)
