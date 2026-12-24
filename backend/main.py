from fastapi import FastAPI

from database.connection import engine, Base
from models.employee import Employee
from routers.employee import router as employee_router

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="Employee Management System",
    description="Employee Management System API",
    version="1.0.0"
)

# Register employee router
app.include_router(employee_router)


@app.get("/")
def home():
    return {
        "message": "Employee Management System API is running successfully!"
    }