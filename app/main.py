from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.ping import router as ping_router
from routes.cart import router as cart_router
from routes.auth import router as auth_router
from routes.product import router as products_router

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registering all routers
app.include_router(ping_router, prefix="/ping", tags=["Ping"])
app.include_router(products_router, prefix="/products", tags=["Products"])
app.include_router(cart_router, prefix="/cart", tags=["Cart"])
app.include_router(auth_router, prefix="/login", tags=["Auth"])
