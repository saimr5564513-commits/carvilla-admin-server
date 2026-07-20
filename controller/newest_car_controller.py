from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends
from config.database import get_db
from model.newest_car_model import Newest_Car_Model
from schema.schemas import Newest_CarCreate


router = APIRouter(prefix="/newest-cars", tags=["Newest Cars"])

@router.post("/" )
def add_newest_cars(newest_car: Newest_CarCreate, db: Session = Depends(get_db)):
    new_newest_car = Newest_Car_Model(**newest_car.dict())
    db.add(new_newest_car)
    db.commit()
    db.refresh(new_newest_car)
    return {"msg": "Newest car Inserted Successfully", "newest_car": new_newest_car}


@router.get("/")
def get_all_newest_cars(db: Session = Depends(get_db)):
    return db.query(Newest_Car_Model).all()

@router.delete("/{newest_car_id}")
def delete_newest_cars(newest_car_id: int, db: Session = Depends(get_db)):
    newest_car = db.query(Newest_Car_Model).filter(Newest_Car_Model.id == newest_car_id).first()
    if newest_car: 
        db.delete(newest_car)
        db.commit()
    return {"msg": "Newest car deleted Successfully.", "newest_car": newest_car}

@router.get("/{newest_car_id}")
def view_one_newest_cars( newest_car_id: int, db: Session = Depends(get_db)):
    newest_car = db.query(Newest_Car_Model).filter(Newest_Car_Model.id == newest_car_id).first()
    if newest_car: 
        return {"msg": "Newest car Found", "newest_car": newest_car}
    return {"msg": "No newest car Found"}
