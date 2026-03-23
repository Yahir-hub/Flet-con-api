from pydantic import BaseModel
from datetime import date

class ProductoBase(BaseModel):
    name: str
    quantity: int
    ingreso_date: date
    min_stock: int
    max_stock: int

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(ProductoBase):
    pass