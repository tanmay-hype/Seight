from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/user", tags=["user"])

@router.get("/me")
def read_current_user(current_user: str = Depends(get_current_user)):
    return {
        "message": "Current user retrieved successfully",
        "email": current_user
    }