from models.database import SessionLocal, User

db = SessionLocal()
try:
    email = "go2amaanraza@gmail.com"
    user = User.get_by_email(db, email)
    if user:
        print(f"User FOUND: ID={user.id}, Email={user.email}")
    else:
        print(f"User NOT FOUND: {email}")
finally:
    db.close()
