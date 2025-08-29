from fastapi import FastAPI
from app.routes.users import router as users_router
from app.routes.ambulance import router as ambulance_router
from app.routes.requests import router as requests_router
from app.db import init_db

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()


# Register routers
app.include_router(users_router)
app.include_router(ambulance_router)

app.include_router(requests_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Ambulance Agent"}