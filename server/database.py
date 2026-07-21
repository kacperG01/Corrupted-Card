from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#Baza danych w pliku
SQLALCHEMY_DATABASE_URL = 'sqlite:///./cc.db'

#Baza danych PostgreSQL na komputerze
#SQLALCHEMY_DATABASE_URL = "postgresql://postgres:admin@127.0.0.1:5432/projector_database"

#Baza danych PostgreSQL na Dockerze
#SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:admin@db/projector_database'

#W przypadku bazy danych w pliku
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False})

#W przypadku PostgreSQL
#engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
