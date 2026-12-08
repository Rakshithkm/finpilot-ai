from fastapi import (
    APIRouter,
    HTTPException,
    Query,
    Response
)

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseSummary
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


# GET ALL EXPENSES WITH OPTIONAL FILTER
@router.get(
    "",
    response_model=list[ExpenseResponse]
)
def get_all_expenses(
    category: str | None = Query(
        default=None,
        min_length=1,
        max_length=50
    )
):

    return expense_service.list_expenses(category)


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