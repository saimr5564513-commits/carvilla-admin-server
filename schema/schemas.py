from pydantic import BaseModel

class Newest_CarCreate(BaseModel):
    
    image_url: str
    heading: str
    paragraph: str
    description: str
    status: str
    button_text: str

class Featured_CarCreate(BaseModel):
    
    image_url: str
    models: str
    heading: str
    price: str
    paragraph: str
    status: str
   


class Services_CardCreate(BaseModel):
    
    image_url: str
    heading: str
    description: str
    status: str

class menuCreate(BaseModel):
    
    menu: str
    m_href: str
    description: str
      
      
    