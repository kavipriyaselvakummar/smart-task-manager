from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ─── AUTH SCHEMAS ────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    """Used when someone registers. We receive these 3 fields."""
    username: str
    email: EmailStr          # EmailStr auto-validates email format
    password: str


class UserResponse(BaseModel):
    """What we send back after creating a user. Never include password!"""
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True  # allows reading from SQLAlchemy model objects


class LoginRequest(BaseModel):
    """Used when someone logs in."""
    email: EmailStr
    password: str


class Token(BaseModel):
    """What we send back after a successful login."""
    access_token: str
    token_type: str           # will always be "bearer"


# ─── TASK SCHEMAS ─────────────────────────────────────────────────────────────

class TaskCreate(BaseModel):
    """Used when creating a new task. Only these fields come from the user."""
    title: str
    description: Optional[str] = ""
    priority: Optional[str] = "medium"
    due_date: Optional[str] = None


class TaskUpdate(BaseModel):
    """Used when editing a task. All fields are optional —
    the user might only want to change the title, for example."""
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None
    completed: Optional[bool] = None


class TaskResponse(BaseModel):
    """What we send back when returning task data."""
    id: int
    user_id: int
    title: str
    description: str
    status: str
    priority: str
    due_date: Optional[str]
    completed: bool
    created_at: datetime

    class Config:
        from_attributes = True