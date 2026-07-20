from sqlalchemy import Column, Integer, String
from config.database import Base

class Menu_Model(Base): 
    __tablename__ = "menus"
    id = Column(Integer, primary_key=True, index = True, autoincrement=True)
    menu = Column(String, nullable = False)
    description = Column(String, nullable=True)
    m_href = Column(String, nullable=True)
    