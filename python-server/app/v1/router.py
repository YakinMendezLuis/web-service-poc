from fastapi import APIRouter

from app.v1.controllers import inventory_controller

api_router = APIRouter(redirect_slashes=False)


# /v1/inventory
api_router.include_router(
    inventory_controller.router,
    prefix="/inventory",
    tags=["inventory"],
)

__all__ = ["api_router"]
