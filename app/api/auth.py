from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.security import create_access_token
from app.db.deps import get_db
from app.repository.user import get_user_by_email, create_user
from app.schemas.user import UserCreate, UserLogin
from app.core.security import hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    #print("USER:", user)
    #print("PASSWORD:", user.password)
    #print("TYPE:", type(user.password))
    #print("LENGTH:", len(user.password))

    existing_user = get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_password = hash_password(user.password)

    new_user = create_user(db, user.email, hashed_password)
    return {"message": "User created successfully", "user_id": new_user.id }

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
   db_user = get_user_by_email(db, user.email)

   if not db_user:
         raise HTTPException(status_code=404, detail="User not found")

   if not verify_password(user.password, db_user.password):
         raise HTTPException(status_code=401, detail="Invalid email or password")

   token = create_access_token(
    data={
        "sub": db_user.email,
        "role": db_user.role 
        }
    )

   return{
        "access_token": token,
        "token_type": "bearer"
   }