# finpilot-ai
An AI-powered full-stack personal finance platform featuring expense management, predictive analytics, intelligent financial insights, and cloud-native architecture.

## Current Features

- RESTful expense management APIs with CRUD operations.
- Pydantic-based request and response validation.
- Modular backend architecture with separation of concerns.
- Case-insensitive expense filtering by category.
- Financial analytics including total, average and highest expenditure.
- Category-wise spending breakdown.
- Decimal-based monetary calculations.
- HTTP error handling and interactive Swagger documentation.

## Development Status

Version 0.3.0 — Backend foundation and financial analytics.

The current implementation uses temporary in-memory storage. PostgreSQL integration and persistent storage are planned for a subsequent development phase.

## Advanced Expense Management — v0.4.0

- Case-insensitive search by expense title and description.
- Category, date range and amount range filtering.
- Dynamic ascending and descending sorting.
- Server-side pagination with pagination metadata.
- Support for combining multiple query parameters.
- Validated query parameters and HTTP error handling.
- Deterministic sorting with expense ID as a secondary key.

### Example API Request

`GET /api/v1/expenses?category=Food&sort_by=amount&sort_order=desc&page=1&page_size=10`

The current implementation uses in-memory storage. Database-level filtering and pagination will be introduced during PostgreSQL integration.