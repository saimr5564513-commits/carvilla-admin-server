from sqlalchemy.orm import Session
from model.services_card_model import Services_Card_Model
from schema.schemas import Services_CardCreate

def add_services_card(db: Session, services_card: Services_CardCreate):
    new_services_card = Services_Card_Model(**services_card.dict())
    db.add(new_services_card)
    db.commit()
    db.refresh(new_services_card)
    return {"msg": "Services card Inserted Successfully", "services_card": new_services_card}

def get_all_services_cards(db: Session):
    return db.query(Services_Card_Model).all()

def delete_services_card(db: Session, services_card_id: int):
    services_card = db.query(Services_Card_Model).filter(Services_Card_Model.id == services_card_id).first()
    if services_card: 
        db.delete(services_card)
        db.commit()
    return {"msg": "Services card deleted Successfully.", "services_card": services_card}

def view_one_services_card(db: Session, services_card_id: int):
    services_card = db.query(Services_Card_Model).filter(Services_Card_Model.id == services_card_id).first()
    if services_card: 
        return {"msg": "Services card Found", "services_card": services_card}
    return {"msg": "No services card  Found"}
#     return {"msg": "No product Found"}