from sqlalchemy import Column, Integer, String
from config.database import Base

class Services_Card_Model(Base): 
    __tablename__ = "services_cards"
    id = Column(Integer, primary_key=True, index = True, autoincrement=True)
    image_url = Column(String, nullable = False)
    heading = Column(String, nullable = False)
    description = Column(String, nullable=True)
    status = Column(String, nullable=True)
    