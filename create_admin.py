# create_admin.py
from app.database import SessionLocal
from app.models import User
from app.routes.auth import get_password_hash

db = SessionLocal()
admin_user = User(username="admin1", hashed_password=get_password_hash("adminpass"), role="admin")
db.add(admin_user)
db.commit()
db.close()
print("Admin created!")
