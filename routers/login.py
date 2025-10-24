from fastapi import APIRouter , Depends 
from models import User
from schemas import UserCreate , UserResponse 
from sqlalchemy.orm import Session 
from database import get_db
router = APIRouter() 

@router.post('/') 
def Login(cred:UserCreate , session : Session = Depends(get_db)) :
    get_user = session.query(User).filter(cred.username == User.username).first()

    if get_user :
        if get_user.password == cred.password :
            return "You are authentiacted"
        else :
            return "Invalid password"
    else :
        return "There is no user like this"