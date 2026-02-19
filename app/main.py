from fastapi import FastAPI
from .routes import auth, admin, student, teacher  # <-- teacher import add karo

app = FastAPI(title="University Portal Management System")

# Register routers
app.include_router(auth.router)     # Login endpoint
app.include_router(admin.router)    # Admin endpoints (dashboard, create-user)
app.include_router(student.router)  # Student endpoints (view own data, etc.)
app.include_router(teacher.router)  # <-- teacher endpoints include karo

# Root endpoint
@app.get("/")
def root():
    return {"message": "University Portal API Running"}
