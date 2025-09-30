from app.core.database import session_local
from app.users.models import User
from app.users.constants import UserRoles
from app.users.utils import hash_pw


def create_admin(email:str, password:str):
    db = session_local()
    try:
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            print(f"Un utilisateur avec l'email {email} existe deja.")
            return
 
        
        admin = User(
            email=email,
            password=hash_pw(password),
            role= UserRoles.ADMIN
        )
        
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print('admin créé!')
        
        
    finally:
        db.close()
        
if __name__ == "__main__":
    # Choose email and pw
    create_admin("kottak@gmail.com", "secret")