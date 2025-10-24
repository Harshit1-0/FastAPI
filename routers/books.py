from fastapi import APIRouter 

book = APIRouter()

@book.get('/')
def get_books() :
    return "These all are the books"