from typing import Annotated
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Request
from starlette import status
from models import Users, GameLog
from database import SessionLocal
from .auth import get_current_user
from passlib.context import CryptContext



router = APIRouter(
    prefix='/user',
    tags=['user']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]
bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

class UserVerification(BaseModel):
    password: str
    new_password: str = Field(min_length=6)

class NewAvatar(BaseModel):
    new_pic: int = Field(ge=0, le=25)



#Pokaż informacje o obecnie zalogowanym użytkowniku.
@router.get('/getcurrent', status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    return db.query(Users).filter(Users.id == user.get('id')).first()



#Zmień hasło obecnie zalogowanego użytkownika.
@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_dependency,
                          user_verification: UserVerification):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    user_model = db.query(Users).filter(Users.id == user.get('id')).first()

    #Zmiana hasła wymaga podania oryginalnego jak i nowego.
    if not bcrypt_context.verify(user_verification.password, user_model.hashed_password):
        raise HTTPException(status_code=401, detail='Error on password change')
    
    user_model.hashed_password = bcrypt_context.hash(user_verification.new_password)
    db.add(user_model)
    db.commit()



#Zmień awatar obecnie zalogowanego użytkownika.
@router.put("/avatar", status_code=status.HTTP_204_NO_CONTENT)
async def change_avatar(user: user_dependency, db: db_dependency,
                          new_avatar: NewAvatar):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    user_model = db.query(Users).filter(Users.id == user.get('id')).first()
    
    user_model.avatar = new_avatar.new_pic
    db.add(user_model)
    db.commit()



#Zobacz w jakich dniach obecnie zalogowany użytkownik grał
@router.get('/getcurrent/dates', status_code=status.HTTP_200_OK)
async def get_user_dates(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    result = db.query(GameLog.game_date).filter(GameLog.user_id == user.get('id')).distinct()

    return [
        {
            "date": row.game_date
        }
        for row in result
    ]