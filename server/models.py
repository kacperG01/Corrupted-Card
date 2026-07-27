from database import Base
from sqlalchemy import Column, ForeignKey, Integer, String, Boolean, Date

#==========[UŻYTKOWNICY]==========

class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    first_name = Column(String)
    last_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String)
    avatar = Column(Integer, default=0)

#==========[GRA]==========

class GameLog(Base):
    __tablename__ = 'game_logs'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    result = Column(Integer)
    rt_vision = Column(Integer)
    rt_wish = Column(Integer)
    rt_truth = Column(Integer)
    game_date = Column(Date)
    corrupted_card = Column(String)