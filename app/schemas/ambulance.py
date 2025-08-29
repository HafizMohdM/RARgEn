from pydantic import BaseModel,ConfigDict, constr

class AmbulanceRequestCreate(BaseModel):
    name: str
    phone_number: constr(min_length=10, max_length=10)
    location: str

class AmbulanceRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    phone_number: str
    location: str


