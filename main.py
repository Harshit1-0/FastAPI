from database import Base , engine
from fastapi import FastAPI 
from routers import items , books , signup , login
Base.metadata.create_all(bind = engine)

app = FastAPI() 
app.include_router(items.router , prefix = '/items' , tags = ['items'])
app.include_router(books.book , prefix = '/book' , tags = ['books'])
app.include_router(signup.router , prefix='/signup' , tags = ['signup'])
app.include_router(login.router , prefix='/login' , tags = ['login'])

