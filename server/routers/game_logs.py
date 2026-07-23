from datetime import date, datetime
from typing import Annotated
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Path, Request
from starlette import status
from models import GameLog, Users
from database import SessionLocal
from .auth import get_current_user

router = APIRouter(
    prefix='/gameLog',
    tags=['gamelog']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

class GamelogRequest(BaseModel):
    result: int = Field()
    rt_vision: int = Field()
    rt_wish: int = Field()
    rt_truth: int = Field()
    game_date: datetime = Field()
    corrupted_card: str = Field()


#==========[ENDPOINTS]==========



#Zwraca wszystkie istniejące logi
@router.get("/read/all", status_code=status.HTTP_200_OK)
async def read_all(db: db_dependency):

    #Nie wymaga autentykacji    
    return db.query(GameLog).all()



#Zwraca konkretny log na podstawie id
@router.get("/read/byid/{gamelog_id}", status_code=status.HTTP_200_OK)
async def read_specific(db: db_dependency,
                        gamelog_id: int = Path(gt=0)):

    #Czy log istnieje?
    gamelog_model = db.query(GameLog).filter(GameLog.id == gamelog_id).first()

    if gamelog_model is None:
        raise HTTPException(status_code=404, detail='Log not found.')
    
    #Nie wymaga autentykacji
    return gamelog_model



#Zwraca konkretny log na podstawie id
@router.get("/read/byuser/{gamelog_userid}", status_code=status.HTTP_200_OK)
async def read_specific(db: db_dependency,
                        gamelog_userid: int = Path(gt=0)):

    #Czy ten użytkownik istnieje?
    user_model = db.query(Users).filter(Users.id == gamelog_userid).first()

    if user_model is None:
        raise HTTPException(status_code=404, detail='That user does not exist.')

    #Czy cokolwiek tam jest?
    gamelog_model = db.query(GameLog).filter(GameLog.user_id == gamelog_userid).all()
    
    return gamelog_model



#Utwórz nowy log gry
@router.post("/create", status_code=status.HTTP_201_CREATED)
async def create_project(user: user_dependency, db: db_dependency,
                      gamelog_request: GamelogRequest):
    
    #Autentykacja
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')

    #Wykorzystujemy GamelogRequest w połączeniu z identyfikatorem użytkownika, pobranym bezpośrednio z tokena.
    gamelog_model = GameLog(
        **gamelog_request.model_dump(),
        user_id=user.get('id')
    )
    db.add(gamelog_model)
    db.commit()

    return gamelog_model

#Utwórz nowy log gry (testowy)
@router.post("/createtest", status_code=status.HTTP_201_CREATED)
async def create_project(db: db_dependency,
                      gamelog_request: GamelogRequest):

    #Wykorzystujemy GamelogRequest w połączeniu z identyfikatorem użytkownika, pobranym bezpośrednio z tokena.
    gamelog_model = GameLog(
        **gamelog_request.model_dump(),
        user_id=1
    )
    db.add(gamelog_model)
    db.commit()

    return gamelog_model

@router.get("/test-auth")
async def test_auth(user: user_dependency):
    return user