from fastapi import FastAPI
from app.routers.expenses import router as expense_router

app = FastAPI(
    title="FinPilot AI",
    description="AI-powered personal finance platform",
    version="0.4.0"
)

app.include_router(expense_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to FinPilot AI"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "FinPilot AI Backend"
    }


@app.get("/api/v1/info")
def project_info():
    return {
        "project": "FinPilot AI",
        "version": "0.1.0",
        "description": "AI-powered financial intelligence"
    }