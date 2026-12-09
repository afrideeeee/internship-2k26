from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI()

class ExpenseIn(BaseModel):
    title: str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)

expenses={}
next_id=1

class ExpenseOut(ExpenseIn):
    id: int
    
@app.post('/expenses', status_code=201, response_model=ExpenseOut)
def create_entry(data: ExpenseIn):
    global next_id
    expense = ExpenseOut(id=next_id, **data.model_dump())
    expenses[next_id] = expense
    next_id += 1
    return expense

@app.get('/expenses', response_model=list[ExpenseOut])
def get_expenses(
    category: str | None = None,
    min_amount: float | None = None,
    max_amount: float | None = None,
):
    if min_amount is not None and max_amount is not None and min_amount > max_amount:
        raise HTTPException(status_code=400, detail='min_amount cannot be greater than max_amount')
    result = list(expenses.values())
    if category is not None:
        result = [e for e in result if e.category.lower() == category.lower()]
    if min_amount is not None:
        result = [e for e in result if e.amount >= min_amount]
    if max_amount is not None:
        result = [e for e in result if e.amount <= max_amount]
    return result

@app.get('/expenses/{expense_id}', response_model=ExpenseOut)
def get_expense(expense_id: int):
    if expense_id not in expenses:
        raise HTTPException(status_code=404, detail='Expense not found')
    return expenses[expense_id]
@app.get('/expenses/summary')
def get_summary(category: str | None = None):
    total_spent = sum(expense.amount for expense in expenses.values() if category is None or expense.category == category)
    expense_count = sum(1 for expense in expenses.values() if category is None or expense.category == category)
    total_per_category={}
    for expense in expenses.values():
        if category is None or expense.category == category:
            total_per_category[expense.category] = total_per_category.get(expense.category, 0) + expense.amount

    return {
        'total_spent': total_spent,
        'expense_count': expense_count,
        'total_per_category': total_per_category
    }
