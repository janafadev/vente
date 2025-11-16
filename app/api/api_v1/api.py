from fastapi import APIRouter

from app.api.api_v1.endpoints import reviews
from app.api.api_v1.endpoints import users
from app.api.api_v1.endpoints import roles
from app.api.api_v1.endpoints import categories
from app.api.api_v1.endpoints import products
from app.api.api_v1.endpoints import orders
from app.api.api_v1.endpoints import cartes
from app.api.api_v1.endpoints import images
from app.api.api_v1.endpoints import suppliers
from app.api.api_v1.endpoints import login
from app.api.api_v1.endpoints import order_details
from app.api.api_v1.endpoints import deliveries
from app.api.api_v1.endpoints import payements
from app.api.api_v1.endpoints import country

api_router = APIRouter()
api_router.include_router(reviews.router, prefix="/reviews", tags=["reviews"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(roles.router, prefix="/roles", tags=["roles"])
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(orders.router, prefix="/orders", tags=["orders"])
api_router.include_router(cartes.router, prefix="/cartes", tags=["cartes"])
api_router.include_router(images.router, prefix="/images", tags=["images"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(login.router, prefix="/login", tags=["login"])
api_router.include_router(order_details.router, prefix="/order_details", tags=["order_details"])
api_router.include_router(deliveries.router, prefix="/deliveries", tags=["deliveries"])
api_router.include_router(payements.router, prefix="/payements", tags=["payements"])
api_router.include_router(country.router, prefix="/country", tags=["country"])
