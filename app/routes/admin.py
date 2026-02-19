from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..dependencies import get_current_user, get_db
from .. import models, schemas
from ..routes.auth import get_password_hash

router = APIRouter(prefix="/admin", tags=["Admin"])

# -------------------------------
# 1️⃣ Dashboard: all users
# -------------------------------
@router.get("/dashboard", response_model=List[schemas.UserOut])
def admin_dashboard(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    users = db.query(models.User).all()
    return users

# -------------------------------
# 2️⃣ Dashboard: filter by role
# -------------------------------
@router.get("/dashboard/{role}", response_model=List[schemas.UserOut])
def dashboard_by_role(
    role: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    users = db.query(models.User).filter(models.User.role == role).all()
    return users

# -------------------------------
# 3️⃣ Admin creates new student/teacher
# -------------------------------
@router.post("/create-user")
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admins only")

    try:
        # -------------------------------
        # Duplicate check
        # -------------------------------
        if db.query(models.User).filter(models.User.username == user.username).first():
            raise HTTPException(status_code=400, detail="Username already exists")
        if db.query(models.User).filter(models.User.email == user.email).first():
            raise HTTPException(status_code=400, detail="Email already exists")

        # -------------------------------
        # Create base User
        # -------------------------------
        new_user = models.User(
            username=user.username,
            email=user.email,
            hashed_password=get_password_hash(user.password),
            role=user.role,
            roll_no=user.roll_no,
            gpa=user.gpa,
            timetable=user.timetable
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # -------------------------------
        # Create related table entry
        # -------------------------------
        if user.role == "teacher":
            new_teacher = models.Teacher(user_id=new_user.id)
            db.add(new_teacher)
            db.commit()
        elif user.role == "student":
            new_student = models.Student(user_id=new_user.id)
            db.add(new_student)
            db.commit()

        return {"message": f"{user.role.capitalize()} created successfully"}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating user: {str(e)}")
