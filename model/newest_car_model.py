from sqlalchemy import Column, Integer, String
from config.database import Base

class Newest_Car_Model(Base): 
    __tablename__ = "newest_cars"
    id = Column(Integer, primary_key=True, index = True, autoincrement=True)
    image_url = Column(String, nullable = False)
    heading = Column(String, nullable = False)
    paragraph = Column(String, nullable=True)
    description = Column(String, nullable=True)
    status = Column(String, nullable=True)
    button_text = Column(String, nullable=True)
    