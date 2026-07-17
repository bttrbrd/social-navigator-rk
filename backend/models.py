from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Table, Text
from sqlalchemy.orm import relationship
import datetime
from database import Base

# Промежуточная таблица для связи Многие-ко-Многим: Льготы <-> Документы
benefit_documents = Table(
    'benefit_documents',
    Base.metadata,
    Column('benefit_id', Integer, ForeignKey('benefits.id', ondelete='CASCADE'), primary_key=True),
    Column('document_id', Integer, ForeignKey('documents.id', ondelete='CASCADE'), primary_key=True)
)

# Промежуточная таблица для связи Многие-ко-Многим: Пользователи <-> Избранные учреждения
user_favorites = Table(
    'user_favorites',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id', ondelete='CASCADE'), primary_key=True),
    Column('facility_id', Integer, ForeignKey('facilities.id', ondelete='CASCADE'), primary_key=True)
)

class Role(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    
    users = relationship("User", back_populates="role")

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role_id = Column(Integer, ForeignKey('roles.id'), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    role = relationship("Role", back_populates="users")
    favorite_facilities = relationship("Facility", secondary=user_favorites, back_populates="favorited_by")

class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    
    benefits = relationship("Benefit", back_populates="category")

class Facility(Base):
    __tablename__ = 'facilities'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    address = Column(String(255), nullable=False)
    # Координаты пока сохраним в виде простых чисел широты и долготы, 
    # чтобы было проще работать без ручной настройки тяжелых бинарников PostGIS на Windows
    latitude = Column(Integer, nullable=False)  # Будем хранить координаты, умноженные на 10^6 для точности, либо Float
    longitude = Column(Integer, nullable=False)
    accessibility_info = Column(Text, nullable=True)
    
    favorited_by = relationship("User", secondary=user_favorites, back_populates="favorite_facilities")

class Benefit(Base):
    __tablename__ = 'benefits'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    
    category = relationship("Category", back_populates="benefits")
    documents = relationship("Document", secondary=benefit_documents, back_populates="benefits")

class Document(Base):
    __tablename__ = 'documents'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    
    benefits = relationship("Benefit", secondary=benefit_documents, back_populates="documents")