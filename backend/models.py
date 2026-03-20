from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class User(Base):
    # __tablename__ tells SQLAlchemy what to name the table in SQLite
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # This sets up the relationship — user.tasks gives you all their tasks.
    # "cascade" means if you delete a user, their tasks are deleted too.
    tasks = relationship("Task", back_populates="owner", cascade="all, delete")


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    # ForeignKey links this task to a user. Every task must belong to someone.
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    title = Column(String, nullable=False)
    description = Column(String, default="")

    # Status can be: "pending", "in_progress", or "completed"
    status = Column(String, default="pending")

    # Priority can be: "low", "medium", or "high"
    priority = Column(String, default="medium")

    due_date = Column(String, nullable=True)   # stored as "YYYY-MM-DD" string
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # This is the reverse of User.tasks — task.owner gives you the User object
    owner = relationship("User", back_populates="tasks")