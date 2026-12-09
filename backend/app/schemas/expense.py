from datetime import date
from decimal import Decimal
from pydantic import BaseModel,Field,ConfigDict


class ExpenseCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )
    
    title: str = Field(min_length=1, max_length=100)
    
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    
    category: str = Field(min_length=1, max_length=50)
    
    description: str = Field(default="", max_length=500)
    
    expense_date: date
    
class ExpenseResponse(ExpenseCreate):
    id: int
    
class ExpenseSummary(BaseModel):
    total_expenses: Decimal
    transaction_count: int
    average_expense: Decimal
    highest_expense: Decimal
    category_breakdown: dict[str, Decimal]
    
class ExpensePage(BaseModel):
    items: list[ExpenseResponse]
    total: int
    page: int
    page_size: int
    total_pages: int