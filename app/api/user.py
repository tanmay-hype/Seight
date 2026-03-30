from fastapi import APIRouter, Depends, HTTPException
from app.core.dependencies import get_current_user
from app.db import session
from app.db.deps import get_db
from app.models.user import User
from app.repository.user import delete_user
from app.core.dependencies import require_role

router = APIRouter(prefix="/user", tags=["user"])

@router.get("/me")
def read_current_user(current_user: str = Depends(get_current_user)):
    return {
        "message": "Current user retrieved successfully",
        "email": current_user
    }

@router.delete("/me")
def delete_my_account(
    db: session = Depends(get_db),
    user = Depends(get_current_user)
):
    return delete_user(db, user)

@router.delete("/{user_id}")
def delete_user_account(
    user_id: int,
    db: session = Depends(get_db),
    admin = Depends(require_role("admin"))
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return delete_user(db, user)    