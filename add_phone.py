from models.database import SessionLocal, User, UserPhoneNumber

def add_phone():
    db = SessionLocal()
    try:
        email = "go2amaanraza@gmail.com"
        phone = "+12673478777"
        
        user = User.get_by_email(db, email)
        if not user:
            print(f"User {email} not found!")
            return

        # Check if already exists
        existing = UserPhoneNumber.get_user_by_phone(db, phone)
        if existing:
            print(f"Phone {phone} is already linked to a user.")
            return

        # Add number
        UserPhoneNumber.add_for_user(db, user.id, phone, friendly_name="Main Number")
        print(f"Successfully added {phone} to user {email}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    add_phone()
