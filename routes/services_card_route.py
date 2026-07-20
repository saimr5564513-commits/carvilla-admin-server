from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schema.schemas import Services_CardCreate
from controller.services_card_controller import add_services_card, delete_services_card, get_all_services_cards, view_one_services_card


router = APIRouter(prefix="/services-cards", tags=["ServicesCards"])



@router.post("/add")
def add_services_card_route(services_card: Services_CardCreate, db: Session = Depends(get_db)):
    return add_services_card(db, services_card)


@router.get("/")
def get_all_services_cards_route(db: Session=Depends(get_db)):
    return get_all_services_cards(db)


@router.delete("/{services_card_id}")
def remove_services_cards(services_card_id: int, db: Session=Depends(get_db)):
    return delete_services_card(db, services_card_id)


@router.get("/{services_card_id}")
def search_one_services_cards(services_card_id: int, db: Session=Depends(get_db)):
    return view_one_services_card(db, services_card_id)