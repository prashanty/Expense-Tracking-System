from fastapi import FastAPI, HTTPException
from datetime import date
import db_helper
from typing import List
from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    amount: int
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expense(expense_date: date):
    expenses = db_helper.fetch_expense_for_date(expense_date)
    if expenses is None:
        raise HTTPException(status_code=500, detail="No data found")
    return expenses
    # return f"Received get expense for date: {date} "

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date, expenses:List[Expense]):
    db_helper.delete_expense_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)

@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=500, detail="No data found")


    total = sum([row['total'] for row in data])
    breakdown = {}
    for row in data:
        percentage = (row['total']/total)*100 if total != 0 else 0
        breakdown[row['category']] = {
            'total': row['total'],
            'percentage': percentage,
        }

    return breakdown

@app.post("/analytics_by_months/")
def get_analytics_by_months(date_range: DateRange):
    data = db_helper.fetch_expenses_summary_by_months(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=500, detail="No data found")

    result = {}
    for row in data:
        result[row['month']] = {
            'total': float(row['total'])
        }
    return result
