from sqlalchemy import Column , Integer , String 
from database import Base


class Item(Base) :
    __tablename__ = 'items' 
    id = Column(Integer , autoincrement=True  , index = True , primary_key=True)
    name = Column(String , index = True) 
    age = Column(Integer , index = True)

class User(Base) : 
    __tablename__ = 'users' 
    id = Column(Integer , primary_key=True)
    username = Column(String  , unique=True , index=True) 
    password = Column(String , index = True)
