from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, ForeignKey 

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key = True, autoincrement = True)
    name = Column(String(50), nullable = False )
    email = Column(String(100), unique = True, nullable = False)
    password_hash = Column(String(500), nullable = False)
    company_id = Column(Integer, ForeignKey = "company.id", nullable = False)
    role = Column(String(50), nullable = False)
    
    
class Company(Base):
    __tablename__ = "company"
    
    id = Column(Integer(50), nullable = False, primary_key = True)
    company_name = Column(String(100), nullable = False)
 
class Document(Base):
    __tablename__ = "document"
    
    id = Column(Integer(50), nullable = False, primary_key = True)
    company_ID = Column(Integer(50),nullable = False, ForeignKey = "company.id")
    user_uploaded_id = Column((Integer(50)), nullable = False, ForeignKey = "users.id")
    