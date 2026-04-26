from sqlmodel import SQLModel
from datetime import datetime


class UserCreate(SQLModel):
    username: str
    email: str
    full_name: str | None = None


class UserRead(SQLModel):
    id: int
    username: str
    email: str
    full_name: str | None = None
    created_at: datetime


class UserUpdate(SQLModel):
    username: str | None = None
    email: str | None = None
    full_name: str | None = None
