from pydantic import BaseModel

class CartBase(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    price: float

class CartCreate(CartBase):
    pass

class CartOut(CartBase):
    id: int

    class Config:
        orm_mode = True
