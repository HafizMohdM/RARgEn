from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db import get_db
from app.models.request import Request
from app.schemas.request import RequestCreate, RequestResponse
from app.models.user import User
import logging
from app.services.parser import parse_accident_details

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/requests",
    tags=["requests"],
)

@router.post("/", response_model=RequestResponse)
def create_request(request: RequestCreate, db: Session = Depends(get_db)):
    try:
        logger.debug(f"Received request: {request}")
        user = db.query(User).filter(User.id == request.user_id).first()
        if not user:
            logger.error(f"User not found: {request.user_id}")
            raise HTTPException(status_code=404, detail="User not found")
        injured_count, accident_type = parse_accident_details(request.description)
        logger.debug(f"Extracted from description → injured_count={injured_count}, accident_type={accident_type}")
        new_request = Request(
            user_id=request.user_id,
            location=request.location,
            description=request.description,
            injured_count =injured_count,
            accident_type =accident_type
        )
        db.add(new_request)
        db.commit()
        db.refresh(new_request)
        logger.debug(f"Created request: {new_request.id}")
        return new_request
    except Exception as e:
        logger.error(f"Error creating request: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.get("/", response_model=List[RequestResponse])
def get_requests(db: Session = Depends(get_db)):
    return db.query(Request).all()

@router.get("/{request_id}", response_model=RequestResponse)
def get_request(request_id: int, db: Session = Depends(get_db)):
    db_request = db.query(Request).filter(Request.id == int(request_id)).first()
    if not db_request:
        raise HTTPException(status_code=404, detail="Request not found")
    return db_request