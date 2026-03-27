from fastapi import APIRouter, Depends
from app.core.dependencies import require_role

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/dashboard")
def admin_dashboard(user: dict = Depends(require_role("admin"))):
    return {"message": f"Welcome to the admin dashboard, {user['email']}!"}

