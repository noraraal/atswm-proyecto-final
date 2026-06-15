from sqlalchemy import Column, Integer, String
from backend.entities.base import Base


class SessionEntity(Base):
    __tablename__ = 'sessions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    token = Column(String(64), unique=True, nullable=False, index=True)
    user_id = Column(Integer, nullable=False)
