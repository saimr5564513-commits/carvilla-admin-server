from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends
from config.database import get_db
from model.featured_car_model import Featured_Car_Model
from schema.schemas import Featured_CarCreate


router = APIRouter(prefix="/featured-cars", tags=["Featured Cars"])

@router.post("/add" )
def add_featured_car( featured_car: Featured_CarCreate, db: Session = Depends(get_db)):
    new_featured_car = Featured_Car_Model(**featured_car.dict())
    db.add(new_featured_car)
    db.commit()
    db.refresh(new_featured_car)
    return {"msg": "Featured car Inserted Successfully", "featured_car": new_featured_car}

@router.get("/")
def get_all_featured_cars(db: Session = Depends(get_db)):
    return db.query(Featured_Car_Model).all()


@router.delete("/{featured_car_id}")
def delete_featured_car( featured_car_id: int, db: Session = Depends(get_db)):
    featured_car = db.query(Featured_Car_Model).filter(Featured_Car_Model.id == featured_car_id).first()
    if featured_car: 
        db.delete(featured_car)
        db.commit()
    return {"msg": "Featured car deleted Successfully.", "featured_car": featured_car}


@router.get("/{featured_car_id}")
def view_one_featured_car( featured_car_id: int, db: Session = Depends(get_db)):
    featured_car = db.query(Featured_Car_Model).filter(Featured_Car_Model.id == featured_car_id).first()
    if featured_car: 
        return {"msg": "Featured car Found", "featured_car": featured_car}
    return {"msg": "No featured car  Found"}
#     return {"msg": "No product Found"}