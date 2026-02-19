from pydantic import BaseModel, EmailStr
from typing import Optional

# ------------------------------
# Input schema for creating users (admin creates student/teacher)
# ------------------------------
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str  # "admin", "teacher", "student"
    roll_no: Optional[str] = None       # For students
    gpa: Optional[float] = None         # For students
    timetable: Optional[str] = None     # For teachers

# ------------------------------
# Input schema for login (generic)
# ------------------------------
class UserLogin(BaseModel):
    email: EmailStr   # Updated from username -> email
    password: str

# ------------------------------
# Generic output schema for dashboard
# ------------------------------
class UserOut(BaseModel):
    id: int
    username: str
    email: Optional[EmailStr] = None   # optional to avoid validation errors
    role: str
    roll_no: Optional[str] = None
    gpa: Optional[float] = None
    timetable: Optional[str] = None

    model_config = {
        "from_attributes": True
    }
