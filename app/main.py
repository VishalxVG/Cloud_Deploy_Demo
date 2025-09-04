from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, crud, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def demo():
    return {"content": "It works"}


@app.get("/items")
def read_items(db: Session = Depends(get_db)):
    return {"items": "Condom"}


@app.post("/items")
def add_item(name: str, db: Session = Depends(get_db)):
    return crud.create_item(db, name)
