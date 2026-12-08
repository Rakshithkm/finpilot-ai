from itertools import count

from fastapi import APIRouter, HTTPException, Response

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse
)


router = APIRouter(
    prefix="/api/v1/expenses",
    tags=["Expenses"]
)


# Temporary in-memory storage
expenses: dict[int, ExpenseResponse] = {}

# Generate unique IDs during this server session
expense_ids = count(1)


# CREATE EXPENSE
@router.post(
    "",
    response_model=ExpenseResponse,
    status_code=201
)
def create_expense(expense: ExpenseCreate):

    expense_id = next(expense_ids)

    new_expense = ExpenseResponse(
        id=expense_id,
        **expense.model_dump()
    )

    expenses[expense_id] = new_expense

    return new_expense


# GET ALL EXPENSES
@router.get(
    "",
    response_model=list[ExpenseResponse]
)
def get_all_expenses():

    return list(expenses.values())


# GET SPECIFIC EXPENSE
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(expense_id: int):

    if expense_id not in expenses:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expenses[expense_id]


# UPDATE EXPENSE
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    expense: ExpenseCreate
):

    if expense_id not in expenses:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    updated_expense = ExpenseResponse(
        id=expense_id,
        **expense.model_dump()
    )

    expenses[expense_id] = updated_expense

    return updated_expense


# DELETE EXPENSE
@router.delete(
    "/{expense_id}",
    status_code=204
)
def delete_expense(expense_id: int):

    if expense_id not in expenses:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    del expenses[expense_id]

    return Response(status_code=204)