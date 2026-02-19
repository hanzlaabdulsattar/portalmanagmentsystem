from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..dependencies import get_db, get_current_user  # Ensure this exists in dependencies.py
from .. import models, schemas
import bcrypt

router = APIRouter(prefix="/teacher", tags=["Teacher"])

# ------------------------------
# View own profile
# ------------------------------
@router.get("/me", response_model=schemas.UserOut)
def get_teacher_profile(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")
    return current_user


# ------------------------------
# Teacher login
# ------------------------------
@router.post("/login", response_model=schemas.UserOut)
def teacher_login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    # Fetch teacher by email and role
    db_user = db.query(models.User).filter(
        models.User.email == user.email,
        models.User.role == "teacher"
    ).first()

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    # Check password using bcrypt
    if not bcrypt.checkpw(user.password.encode(), db_user.hashed_password.encode()):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    return db_user
