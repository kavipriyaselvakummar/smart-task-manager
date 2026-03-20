from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models, schemas, auth

# APIRouter groups related routes together.
# We'll attach this to the main app in main.py with a prefix of "/auth"
router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=schemas.UserResponse, status_code=201)
def register(user_data: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    1. Check if email or username is already taken
    2. Hash the password
    3. Save the new user to the database
    4. Return the user (without password)
    """
    # Check if email already exists
    existing_email = db.query(models.User).filter(
        models.User.email == user_data.email
    ).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Check if username already exists
    existing_username = db.query(models.User).filter(
        models.User.username == user_data.username
    ).first()
    if existing_username:
        raise HTTPException(status_code=400, detail="Username already taken")

    # Create the new user object
    new_user = models.User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=auth.hash_password(user_data.password)
    )

    db.add(new_user)       # stage the insert
    db.commit()            # write to database
    db.refresh(new_user)   # reload from DB to get the generated id + created_at
    return new_user


@router.post("/login", response_model=schemas.Token)
def login(login_data: schemas.LoginRequest, db: Session = Depends(get_db)):
    """
    Log in an existing user.
    1. Find the user by email
    2. Verify their password
    3. Return a JWT token they can use for future requests`
    """
    user = db.query(models.User).filter(
        models.User.email == login_data.email
    ).first()

    # Use the same error for "user not found" and "wrong password"
    # so attackers can't tell which one it is
    if not user or not auth.verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Create a token with the user's email stored inside it
    token = auth.create_access_token(data={"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}