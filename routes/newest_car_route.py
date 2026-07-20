# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from config.database import get_db
# from schema.newest_car_schema import Newest_CarCreate
# from controller.newest_car_controller import add_newest_cars, delete_newest_cars, get_all_newest_cars, view_one_newest_cars

# from server.schema.newest_car_schema import Newest_CarCreate

# router = APIRouter(prefix="/newest-cars", tags=["Newest Cars"])



# @router.post("/")
# def add_newest_car_route(newest_car: Newest_CarCreate, db: Session = Depends(get_db)):
#     return add_newest_cars(db, newest_car)


# @router.get("/")
# def get_all_newest_cars_route(db: Session=Depends(get_db)):
#     return get_all_newest_cars(db)


# @router.delete("/{newest_car_id}")
# def remove_newest_cars(newest_car_id: int, db: Session=Depends(get_db)):
#     return delete_newest_cars(db, newest_car_id)


# @router.get("/{newest_car_id}")
# def search_one_newest_cars(newest_car_id: int, db: Session=Depends(get_db)):
#     return view_one_newest_cars(db, newest_car_id)