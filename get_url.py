from models.database import SessionLocal, User
import sys
import os
from dotenv import load_dotenv

load_dotenv()

def get_url():
    db = SessionLocal()
    try:
        email = "go2amaanraza@gmail.com"
        user = User.get_by_email(db, email)
        if not user:
            print(f"User {email} not found!")
            return

        token = user.ensure_swml_token(db)
        base_url = os.getenv("SWML_PROXY_URL_BASE")
        
        # Check basic auth
        user_auth = os.getenv("SWML_BASIC_AUTH_USER")
        pass_auth = os.getenv("SWML_BASIC_AUTH_PASSWORD")
        
        if user_auth and pass_auth:
            from urllib.parse import urlparse
            p = urlparse(base_url)
            base_url = f"{p.scheme}://{user_auth}:{pass_auth}@{p.netloc}"
            
        full_url = f"{base_url}/swml/{token}"
        print(f"SWML URL: {full_url}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    get_url()
