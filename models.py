from sqlalchemy import Column, Integer, String
from database import Base

class Expense(Base):
    __tablename__ = "expense"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True)
    amount = Column(Integer)
    category = Column(String, unique=True)
    month = Column(String)
    weak = Column(String)
    day = Column(String)
    salary = Column(Integer)
    
