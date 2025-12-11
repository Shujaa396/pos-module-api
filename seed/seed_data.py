from app.db import SessionLocal
from app.models.user import User
from app.models.product import Product
from app.models.cart import Cart

db = SessionLocal()

# Add a test user
user = User(email="test@example.com", password="hashed")  # use proper hash
db.add(user)
db.commit()
db.refresh(user)

# Add sample product
product = Product(name="Sample", price=10, stock=50)
db.add(product)
db.commit()
db.refresh(product)

# Add cart entry
cart = Cart(user_id=user.id, product_id=product.id, quantity=2)
db.add(cart)
db.commit()
