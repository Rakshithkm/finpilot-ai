from datetime import date
from decimal import Decimal
from typing import Literal

from fastapi import (
    APIRouter,
    HTTPException,
    Query,
    Response
)

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseSummary,
    ExpensePage
)

from app.services import expense_service


router = APIRouter(
    prefix="/api/v1/expenses",
    tags=["Expenses"]
)


# CREATE EXPENSE
@router.post(
    "",
    response_model=ExpenseResponse,
    status_code=201
)
def create_expense(expense: ExpenseCreate):

    return expense_service.create_expense(expense)


# GET ALL EXPENSES WITH FILTERING, SORTING AND PAGINATION
@router.get(
    "",
    response_model=ExpensePage
)
def get_all_expenses(

    category: str | None = Query(
        default=None,
        min_length=1,
        max_length=50
    ),

    search: str | None = Query(
        default=None,
        min_length=1,
        max_length=100
    ),

    start_date: date | None = None,

    end_date: date | None = None,

    min_amount: Decimal | None = Query(
        default=None,
        ge=0
    ),

    max_amount: Decimal | None = Query(
        default=None,
        ge=0
    ),

    sort_by: Literal[
        "expense_date", "amount", "title", "id"
    ] = "expense_date",

    sort_order: Literal[
        "asc", "desc"
    ] = "desc",

    page: int = Query(
        default=1,
        ge=1
    ),

    page_size: int = Query(
        default=10,
        ge=1,
        le=100
    )
):

    # Validate date range
    if (
        start_date is not None
        and end_date is not None
        and start_date > end_date
    ):
        raise HTTPException(
            status_code=422,
            detail="start_date must be on or before end_date"
        )

    # Validate amount range
    if (
        min_amount is not None
        and max_amount is not None
        and min_amount > max_amount
    ):
        raise HTTPException(
            status_code=422,
            detail="min_amount must not exceed max_amount"
        )

    return expense_service.search_expenses(
        category=category,
        search=search,
        start_date=start_date,
        end_date=end_date,
        min_amount=min_amount,
        max_amount=max_amount,
        sort_by=sort_by,
        sort_order=sort_order,
        page=page,
        page_size=page_size
    )


# GET FINANCIAL SUMMARY
@router.get(
    "/summary",
    response_model=ExpenseSummary
)
def get_summary():

    return expense_service.get_summary()


# GET SPECIFIC EXPENSE
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(expense_id: int):

    expense = expense_service.get_expense(expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


# UPDATE EXPENSE
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    expense: ExpenseCreate
):

    updated = expense_service.update_expense(
        expense_id,
        expense
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return updated


# DELETE EXPENSE
@router.delete(
    "/{expense_id}",
    status_code=204
)
def delete_expense(expense_id: int):

    if not expense_service.delete_expense(expense_id):

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return Response(status_code=204)