from sqlalchemy.orm import Session
from model.menu_models import Menu_Model
from schema.schemas import menuCreate

def add_menu_item(db: Session, menu_item: menuCreate):
    new_menu_item = Menu_Model(**menu_item.dict())
    db.add(new_menu_item)
    db.commit()
    db.refresh(new_menu_item)
    return {"msg": "Menu item Inserted Successfully", "menu_item": new_menu_item}

def get_all_menu_items(db: Session):
    return db.query(Menu_Model).all()

def delete_menu_item(db: Session, menu_id: int):
    menu_item = db.query(Menu_Model).filter(Menu_Model.id == menu_id).first()
    if menu_item: 
        db.delete(menu_item)
        db.commit()
    return {"msg": "Menu item deleted Successfully.", "menu_item": menu_item}

def view_one_menu_item(db: Session, menu_id: int):
    menu_item = db.query(Menu_Model).filter(Menu_Model.id == menu_id).first()
    if menu_item: 
        return {"msg": "Menu item Found", "menu_item": menu_item}
    return {"msg": "No menu item Found"}
#     return {"msg": "No product Found"}