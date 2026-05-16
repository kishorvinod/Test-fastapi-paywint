from fastapi import FastAPI, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/expense/")
def create_expense(name: str, amount: float, category: str, month: str ,week : str, day :str, salary : float, db: Session = Depends(get_db)):
    db_user = models.Expense(name=name, amount=amount, category=category, month=month, weak=week, day=day, salary=salary)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/expenses/")
def read_users(db: Session = Depends(get_db)):
    return db.query(models.Expense).all()

@app.get("/expense/{expense_id}")
def read_user(expense_id: int, db: Session = Depends(get_db)):
    return db.query(models.Expense).filter(models.Expense.id == expense_id).first()

@app.put("/expense/{expense_id}")
def update_expense(expense_id: int, name: str, amount: float, category: str, db: Session = Depends(get_db)):
    db_expense = db.query(models.Expense).filter(models.Expense.id == expense_id).first()
    if db_expense is None:
        return {"error": "Expense not found"}
    db_expense.name = name
    db_expense.amount = amount
    db_expense.category = category
    db.commit()
    return db_expense

@app.delete("/expense/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)): 
    db_expense = db.query(models.Expense).filter(models.Expense.id == expense_id).first()
    if db_expense is None:
        return {"error": "Expense not found"}
    db.delete(db_expense)
    db.commit()
    return {"message": "Expense deleted successfully"}

@app.get("/expenses/filter/month/{month}")
def filter_expenses(month: str, db: Session = Depends(get_db)):
    return db.query(models.Expense).filter(models.Expense.month == month).all()

@app.get("/total/category/{category}")
def total_by_category(category: str, db: Session = Depends(get_db)):
    total = db.query(models.Expense).filter(models.Expense.category == category).with_entities(func.sum(models.Expense.amount)).scalar()
    return {"category": category, "total": total, "salary": db.query(models.Expense).with_entities(func.sum(models.Expense.salary)).scalar()}