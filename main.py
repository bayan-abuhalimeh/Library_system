from fastapi import FastAPI
from api.books_routes import router as books_router
from api.members_routes import router as members_router
from infrastructure.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(books_router, prefix="/books", tags=["Books"])
app.include_router(members_router, prefix="/members", tags=["Members"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the BookLibrary API!"}
