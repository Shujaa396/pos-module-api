from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Sample cart storage
cart = []

# Request model for POST and PATCH
class CartItem(BaseModel):
    product_id: int
    quantity: int

# GET all cart items
@router.get("")
def get_cart():
    return cart

# ADD item to cart
@router.post("")
def add_to_cart(item: CartItem):
    cart.append(item)
    return {"message": "Item added", "cart": cart}

# UPDATE item quantity
@router.patch("")
def update_cart(item: CartItem):
    for i in cart:
        if i.product_id == item.product_id:
            i.quantity = item.quantity
            return {"message": "Quantity updated", "cart": cart}
    raise HTTPException(status_code=404, detail="Product not found in cart")

# DELETE item by product ID
@router.delete("/{product_id}")
def delete_cart(product_id: int):
    global cart
    cart = [i for i in cart if i.product_id != product_id]
    return {"message": "Item deleted", "cart": cart}
