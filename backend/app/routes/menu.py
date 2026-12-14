
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.menu import MenuItem
from app.schemas.menu import MenuItemResponse

router = APIRouter(
    prefix="/api/menu",
    tags=["Menu"]
)


@router.get("/", response_model=list[MenuItemResponse])
def get_menu(db: Session = Depends(get_db)):
    statement = select(MenuItem).where(
        MenuItem.available.is_(True)
    )

    menu_items = db.scalars(statement).all()

    return menu_items
