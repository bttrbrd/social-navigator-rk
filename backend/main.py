from fastapi import FastAPI
from sqlalchemy import text
from database import engine

app = FastAPI(
    title="Социальный навигатор Сыктывкара",
    description="REST API геоинформационной системы",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Социальный навигатор Сыктывкара работает!"
    }

@app.get("/db-check")
def db_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "База данных подключена"}