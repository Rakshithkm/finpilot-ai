from decimal import Decimal, ROUND_HALF_UP
from itertools import count

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseSummary
)


# Temporary in-memory storage
_expenses: dict[int, ExpenseResponse] = {}

_expense_ids = count(1)


def create_expense(expense: ExpenseCreate) -> ExpenseResponse:
    expense_id = next(_expense_ids)

    new_expense = ExpenseResponse(
        id=expense_id,
        **expense.model_dump()
    )

    _expenses[expense_id] = new_expense

    return new_expense


def list_expenses(category: str | None = None) -> list[ExpenseResponse]:
    records = list(_expenses.values())

    if category is not None:
        return [
            expense for expense in records
            if expense.category.casefold()
            == category.strip().casefold()
        ]

    return records


def get_expense(expense_id: int) -> ExpenseResponse | None:
    return _expenses.get(expense_id)


def update_expense(expense_id: int,expense: ExpenseCreate) -> ExpenseResponse | None:
    if expense_id not in _expenses:
        return None

    updated = ExpenseResponse(
        id=expense_id,
        **expense.model_dump()
    )
    _expenses[expense_id] = updated

    return updated


def delete_expense(expense_id: int) -> bool:
    return _expenses.pop(expense_id, None) is not None


#Summary
def get_summary() -> ExpenseSummary:
    records = list_expenses()

    zero = Decimal("0.00")

    # Calculate total expenditure
    total = sum((expense.amount for expense in records),zero)

    # Count transactions
    transaction_count = len(records)

    # Calculate average expense
    average = (total / transaction_count).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    ) if transaction_count else zero

    # Find highest expense
    highest = max((expense.amount for expense in records),default=zero)

    # Calculate category-wise expenditure
    category_breakdown: dict[str, Decimal] = {}

    for expense in records:
        category = expense.category.casefold()
        category_breakdown[category] = (
            category_breakdown.get(category, zero)
            + expense.amount
        )

    return ExpenseSummary(
        total_expenses=total,
        transaction_count=transaction_count,
        average_expense=average,
        highest_expense=highest,
        category_breakdown=category_breakdown
    )