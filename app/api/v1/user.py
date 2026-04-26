from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.db.base import get_session
from app.services.user_service import UserService
from app.schemas.user import UserCreate, UserRead, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserRead)
def create_user(user_data: UserCreate, session: Session = Depends(get_session)):
    service = UserService(session)
    return service.create_user(user_data)
    
@router.get("/", response_model=list[UserRead])
def get_users(session: Session = Depends(get_session)):
    service = UserService(session)
    return service.get_users()

@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, session: Session = Depends(get_session)):
    service = UserService(session)
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.patch("/{user_id}", response_model=UserRead)
def update_user(user_id: int, user_data: UserUpdate, session: Session = Depends(get_session)):
    service = UserService(session)
    user = service.update_user(user_id, user_data)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/{user_id}")
def delete_user(user_id: int, session: Session = Depends(get_session)):
    service = UserService(session)
    result = service.delete_user(user_id)
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return result