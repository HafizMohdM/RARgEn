from .users import router as users_router
from .ambulance import router as ambulance_router
from .requests import router as requests_router

__all__ = ["users_router" , "ambulance_router","requests_router"]