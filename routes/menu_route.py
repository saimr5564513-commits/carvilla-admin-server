from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schema.schemas import menuCreate
from controller.menu_cotroller import add_menu_item, delete_menu_item, get_all_menu_items, view_one_menu_item 

router = APIRouter(prefix="/menu", tags=["Menu"])



@router.post("/add")
def add_menu_item_route(menu_item: menuCreate, db: Session = Depends(get_db)):
    return add_menu_item(db, menu_item)


@router.get("/")
def get_all_menu_items_route(db: Session=Depends(get_db)):
    return get_all_menu_items(db)


@router.delete("/{menu_id}")
def remove_menu_items(menu_id: int, db: Session=Depends(get_db)):
    return delete_menu_item(db, menu_id)


@router.get("/{menu_id}")
def search_one_menu_items(menu_id: int, db: Session=Depends(get_db)):
    return view_one_menu_item(db, menu_id)