from fastapi import APIRouter , Depends  
from models import User 
from schemas import UserCreate , UserResponse 
from database import get_db
from sqlalchemy.orm import Session 

router = APIRouter() 

@router.post('/' , response_model = UserResponse) 
def signUp (user : UserCreate , session : Session = Depends(get_db)) :
    new_user = User(username = user.username , password = user.password)
    session.add(new_user)
    session.commit()
    return new_user 
@router.get('/' , response_model = list[UserResponse]) 
def get_user(session : Session = Depends(get_db)) :
    get_all_user = session.query(User).all()
    return get_all_user