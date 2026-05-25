from fastapi import FastAPI
from app.database.connection import engine, Base

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return{"message": "Habit Tracker API"}
