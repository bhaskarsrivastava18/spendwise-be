from pydantic import BaseModel,EmailStr
from uuid import UUID
from typing import Optional
class UserCreate(BaseModel):
    name:str
    email:EmailStr
    password:str
    gender:str
class UserResponse(BaseModel):
    id:UUID
    name:str
    email:str
    gender:str
    
    class Config:
        from_attributes=True
    