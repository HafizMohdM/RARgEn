from pydantic import BaseModel,ConfigDict, constr
from datetime import datetime

class UserBase(BaseModel):
    name: str
    phone_number: constr(min_length=10, max_length=10)
    location: str

class UserCreate(UserBase):
    """Used when creating a new user"""
    pass

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime