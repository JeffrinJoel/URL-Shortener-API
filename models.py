from sqlalchemy import Column, Integer, String, DateTime
from database import Base

class Url(Base):
    __tablename__ = "urls"
    
    id = Column(Integer, primary_key=True)
    shortened_url = Column(String, unique=True)
    long_url = Column(String)
    created_at = Column(DateTime)
    