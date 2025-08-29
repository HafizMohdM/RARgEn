from pydantic import BaseModel, ConfigDict
from datetime import datetime

class RequestCreate(BaseModel):
    user_id: int
    location: str
    description: str

class RequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    location: str
    description: str | None = None
    injured_count: int | None = None
    accident_type: str | None = None
    status: str
    created_at: datetime

