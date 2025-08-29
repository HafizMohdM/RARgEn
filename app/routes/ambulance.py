from fastapi import APIRouter ,Depends
from app.schemas.ambulance import AmbulanceRequestCreate, AmbulanceRequestResponse
from sqlalchemy.orm import Session
from app.db import get_db
from app.db import engine
from app.db import SessionLocal
from app.models.ambulance import AmbulanceRequest
from sqlalchemy import text

router = APIRouter(
    prefix="/ambulance",
    tags=["Ambulance"]
)


@router.get("/")
def read_root():
    return {"message": "Hello, World! 🚑 Ambulance Agent is live"}


@router.post("/request",response_model=AmbulanceRequestResponse)
def request_ambulance(ambulance_request: AmbulanceRequestCreate,db: Session = Depends(get_db)):
    db_request = AmbulanceRequest(
        name=ambulance_request.name,
        phone_number=ambulance_request.phone_number,
        location=ambulance_request.location,
    )
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

@router.get("/request",response_model=list[AmbulanceRequestResponse])
def get_requests(db: Session = Depends(get_db)):
    return db.query(AmbulanceRequest).all()


@router.post("/db-check")
def db_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return{"status": "Database connected successfully"}
    except Exception as e:
        return {"status": f"Database connection failed: {str(e)}"}