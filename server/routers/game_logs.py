from datetime import date, datetime
from typing import Annotated
from pydantic import BaseModel, Field
from sqlalchemy import func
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


#====================[READ]====================


#Zwraca wszystkie istniejące logi
@router.get("/read/all", status_code=status.HTTP_200_OK)
async def read_all(db: db_dependency):

    #Nie wymaga autentykacji    
    return db.query(GameLog).all()

#Zwraca wszystkie istniejące logi z konkretnej daty
@router.get("/read/all/{gamelog_date}", status_code=status.HTTP_200_OK)
async def read_all_bydate(db: db_dependency, gamelog_date: date = Path()):

    #Nie wymaga autentykacji    
    return db.query(GameLog).filter(GameLog.game_date == gamelog_date).all()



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



#Zwraca logi danego użytkownika
@router.get("/read/byuser/{gamelog_userid}", status_code=status.HTTP_200_OK)
async def read_byuser(db: db_dependency,
                        gamelog_userid: int = Path(gt=0)):

    #Czy ten użytkownik istnieje?
    user_model = db.query(Users).filter(Users.id == gamelog_userid).first()

    if user_model is None:
        raise HTTPException(status_code=404, detail='That user does not exist.')

    #Czy cokolwiek tam jest?
    gamelog_model = db.query(GameLog).filter(GameLog.user_id == gamelog_userid).all()
    
    return gamelog_model

#Zwraca logi danego użytkownika z konkretnej daty
#Przykładowa data: 2026-07-22 rok-miesiąc-dzień
@router.get("/read/byuser/{gamelog_userid}/{gamelog_date}", status_code=status.HTTP_200_OK)
async def read_byuser_bydate(db: db_dependency,
                        gamelog_userid: int = Path(gt=0),
                        gamelog_date: date = Path()):

    #Czy ten użytkownik istnieje?
    user_model = db.query(Users).filter(Users.id == gamelog_userid).first()

    if user_model is None:
        raise HTTPException(status_code=404, detail='That user does not exist.')

    #Czy cokolwiek tam jest?
    gamelog_model = db.query(GameLog).filter(GameLog.user_id == gamelog_userid).filter(GameLog.game_date == gamelog_date).all()
    
    return gamelog_model



#====================[COUNT]====================



#Liczy wszystkie istniejące logi dla każdego użytkownika
@router.get("/count/user/all", status_code=status.HTTP_200_OK)
async def count_byuser_all(db: db_dependency):

    #Nie wymaga autentykacji
    result = (
        db.query(Users.username, func.count(GameLog.id).label("count"))
        .join(Users)
        .group_by(Users.username)
        .all()
    )

    return [
        {
            "user": row.username,
            "count": row.count
        }
        for row in result
    ]

#Liczy wszystkie istniejące logi danego użytkownika
@router.get("/count/user/{gamelog_userid}", status_code=status.HTTP_200_OK)
async def count_byuser_specific(db: db_dependency, gamelog_userid: int = Path(gt=0)):

    #Nie wymaga autentykacji    
    return db.query(GameLog).filter(GameLog.user_id == gamelog_userid).count()

#Liczy wszystkie istniejące logi z wszystkich dat
@router.get("/count/date/all", status_code=status.HTTP_200_OK)
async def count_bydate_all(db: db_dependency):

    #Nie wymaga autentykacji
    result = (
        db.query(GameLog.game_date, func.count(GameLog.id).label("count"))
        .group_by(GameLog.game_date)
        .all()
    )

    return [
        {
            "date": row.game_date,
            "count": row.count
        }
        for row in result
    ]

#Liczy wszystkie istniejące logi z konkretnej daty
@router.get("/count/date/{gamelog_date}", status_code=status.HTTP_200_OK)
async def count_bydate_specific(db: db_dependency, gamelog_date: date = Path()):

    #Nie wymaga autentykacji    
    return db.query(GameLog).filter(GameLog.game_date == gamelog_date).count()



#Liczy ile razy pojawiły się poszczególne numery kart
@router.get("/count/card/all", status_code=status.HTTP_200_OK)
async def count_bycard_all(db: db_dependency):

    #Nie wymaga autentykacji
    result = (
        db.query(GameLog.corrupted_card.label("number"), 
                 func.count(GameLog.id).label("count"))
        .group_by(GameLog.corrupted_card)
        .all()
    )

    return [
        {
            "number": row.number,
            "count": row.count
        }
        for row in result
    ]



#Liczy ile sukcesów i porażek wszyscy gracze mieli
@router.get("/count/result/all", status_code=status.HTTP_200_OK)
async def count_byresult_all(db: db_dependency):

    #Nie wymaga autentykacji
    result = (
        db.query(GameLog.result.label("result"), 
                 func.count(GameLog.id).label("count"))
        .group_by(GameLog.result)
        .all()
    )

    return [
        {
            "result": row.result,
            "count": row.count
        }
        for row in result
    ]


#====================[POST]====================



#Utwórz nowy log gry
@router.post("/create", status_code=status.HTTP_201_CREATED)
async def create_log(user: user_dependency, db: db_dependency,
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