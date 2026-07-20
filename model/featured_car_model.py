from sqlalchemy import Column, Integer, String
from config.database import Base

class Featured_Car_Model(Base): 
    __tablename__ = "featured_cars"
    id = Column(Integer, primary_key=True, index = True, autoincrement=True)
    image_url = Column(String, nullable = False)
    models = Column(String, nullable = False)
    heading = Column(String, nullable=True)
    price = Column(String, nullable=True)
    paragraph = Column(String, nullable=True)
    status = Column(String, nullable=True)
    