from pydantic import BaseModel, Field
from datetime import date


class PurchaseItem(BaseModel):
    item_name: str
    amount: float = Field(ge=0)
    category: str


class ShoppingTrip(BaseModel):
    store: str
    purchase_date: date
    items: list[PurchaseItem]