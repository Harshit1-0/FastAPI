from fastapi import APIRouter , Depends
from models import Item
from schemas import ItemCreate, ItemResponse
from database import get_db 
from sqlalchemy.orm import Session
from models import  Item

router = APIRouter()


@router.get('/' , response_model=list[ItemResponse]) 
def get_all_item(session : Session = Depends(get_db)) :
    get_data = session.query(Item).all() 
    return get_data

@router.post('/' , response_model = ItemResponse)
def postItem(item : ItemCreate , session : Session = Depends(get_db)):
    new_item = Item(name = item.name , age = item.age )
    session.add(new_item) 
    session.commit() 
    return new_item


@router.put('/{id}' , response_model=ItemResponse) 
def putItem(id , item:ItemCreate , session : Session = Depends(get_db) ):
    existed_item = session.query(Item).filter(id == Item.id).first()
    if existed_item :
        existed_item.name = item.name 
        existed_item.age = item.age
        session.commit()
        return existed_item
    else:
        return f'There is no id like {id}'

@router.delete('/{id}')
def deleteItem(id , item:ItemCreate , session:Session = Depends(get_db)) :
    existed_item = session.query(Item).filter(id == Item.id).first() 
    if existed_item :
        session.delete(existed_item) 
        return existed_item 
    else :
        return "There is no id like you provided"