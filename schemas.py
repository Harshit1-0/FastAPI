from pydantic import BaseModel

class ItemCreate(BaseModel) :
    name : str 
    age : int 

class ItemResponse(BaseModel) :
    id : int 
    name : str 
    age : int 
    class config :
        orm_mode = True 



class UserCreate(BaseModel) :
    username : str 
    password : str 

class UserResponse (BaseModel) :
    username : str 
    password : str 
    class Config : 
        orm_mode = True 



