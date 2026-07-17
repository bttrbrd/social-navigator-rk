import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Строка подключения к твоей локальной базе данных PostgreSQL
# Замени 'твой_пароль' на тот пароль, который ты вводила в pgAdmin
DATABASE_URL = "postgresql://postgres:root@localhost:5432/social_navigator_v2"

# Вот он — наш engine (движок подключения), который ищет main.py
engine = create_engine(
    DATABASE_URL, 
    client_encoding='utf8',
    pool_pre_ping=True
)

# Создаем фабрику сессий для связи с БД
SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False, 
    bind=engine
    )

# Базовый класс, от которого наследуются модели
Base = declarative_base()

# Функция для получения доступа к базе в запросах FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()