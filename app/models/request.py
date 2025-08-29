#Represents someone reporting an accident.

from sqlalchemy import Column, Integer, String ,ForeignKey,DateTime, func
from sqlalchemy.orm import relationship
from app.db import Base

class Request(Base):
    __tablename__ = "requests"

    id=Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    location=Column(String, nullable=False)
    description=Column(String, nullable=True)

    injured_count = Column(Integer, nullable=True)
    accident_type = Column(String, nullable=True)


    status=Column(String, default="pending")
    created_at = Column(DateTime(timezone=True),server_default=func.now())
#Relationship : A request belongs to one user only
    user=relationship("User", backref="requests")