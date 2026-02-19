from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..dependencies import get_db
from .. import models, schemas
import bcrypt

router = APIRouter(prefix="/student", tags=["Student"])

@router.post("/login", response_model=schemas.UserOut)
def student_login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    # Check if user exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    # ✅ Corrected password check
    if not bcrypt.checkpw(user.password.encode(), db_user.hashed_password.encode()):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    return db_user
