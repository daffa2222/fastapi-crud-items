from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal, engine

# Membuat tabel database
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI CRUD Items API")


# Homepage endpoint
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI CRUD Items API"}


# Dependency database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Menambahkan data contoh saat server start
@app.on_event("startup")
def add_sample_data():
    db = SessionLocal()

    if db.query(models.Item).count() == 0:
        item1 = models.Item(
            name="Smart Watch",
            description="Fitness smartwatch with heart rate monitor"
        )

        item2 = models.Item(
            name="Wireless Earbuds",
            description="Bluetooth earbuds with active noise cancelling"
        )

        item3 = models.Item(
            name="Portable SSD",
            description="1TB high-speed external SSD storage"
        )

        db.add_all([item1, item2, item3])
        db.commit()

    db.close()


# Endpoint GET semua items
@app.get("/items/", response_model=list[schemas.Item])
def read_items(db: Session = Depends(get_db)):
    items = db.query(models.Item).all()
    return items


# Endpoint GET item berdasarkan ID
@app.get("/items/{item_id}", response_model=schemas.Item)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return item