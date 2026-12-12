from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

class MenuItemCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str | None = None
    price: Decimal = Field(
        gt=0,
        max_digits=10,
        decimal_places=2
    )
    category: str
    image_url: str | None = None
    available: bool = True

class MenuItemResponse(MenuItemCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)