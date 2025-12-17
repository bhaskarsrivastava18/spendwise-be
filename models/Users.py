from sqlalchemy import Column,String,Enum
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from core.database import Base

class GenderEnum(enum.Enum):
    male = "male"
    female = "female"
    other = "other"

class Users(Base):
    __tablename__="users"
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default = uuid.uuid4
    )
    
    name = Column(String(20))
    gender = Column(String(10), nullable=False)
    email=Column(String(50))
    password_hash=Column(String(255))
    
    
    