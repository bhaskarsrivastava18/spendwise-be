from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from models.Users import Users
from schemas.Users import UserCreate,UserResponse
from core.security import hash_pass
router=APIRouter(prefix="/auth",tags=["Auth"])
@router.post("/register",response_model=UserResponse)
def register_user(user:UserCreate ,db:Session=Depends(get_db)):
    existing_user=db.query(Users).filter(Users.email==user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="email already registered")
    new_user=Users(
        name=user.name,
        email=user.email,
        password_hash=hash_pass(user.password),
        gender=user.gender
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
    
