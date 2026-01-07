"""
User management endpoints
CRUD operations for users with MySQL database
"""
from fastapi import APIRouter, HTTPException, status, Query, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.user import User, UserCreate, UserUpdate, UserResponse
from app.repository import user_repository

router = APIRouter()


@router.get("/", response_model=List[User], summary="Get All Users")
async def get_users(
    skip: int = Query(0, ge=0, description="Number of users to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of users to return"),
    db: Session = Depends(get_db)
):
    """
    Retrieve a list of users with pagination from MySQL database
    
    - **skip**: Number of records to skip (for pagination)
    - **limit**: Maximum number of records to return
    """
    users = user_repository.get_users(db, skip=skip, limit=limit)
    return users


@router.get("/{user_id}", response_model=User, summary="Get User by ID")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific user by ID from database
    
    - **user_id**: The ID of the user to retrieve
    """
    user = user_repository.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    return user


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Create New User")
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Create a new user in database
    
    - **username**: Unique username
    - **email**: User's email address
    - **full_name**: User's full name
    - **password**: User's password (will be hashed)
    """
    # Check if email already exists
    db_user = user_repository.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if username already exists
    db_user = user_repository.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    new_user = user_repository.create_user(db=db, user=user)
    
    return UserResponse(
        success=True,
        message="User created successfully",
        data=User(
            id=new_user.id,
            username=new_user.username,
            email=new_user.email,
            full_name=new_user.full_name,
            is_active=new_user.is_active
        )
    )


@router.put("/{user_id}", response_model=User, summary="Update User")
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing user in database
    
    - **user_id**: The ID of the user to update
    """
    updated_user = user_repository.update_user(db, user_id=user_id, user_update=user_update)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    
    return updated_user


@router.delete("/{user_id}", summary="Delete User")
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    """
    Delete a user by ID from database
    
    - **user_id**: The ID of the user to delete
    """
    deleted_user = user_repository.delete_user(db, user_id=user_id)
    if not deleted_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    
    return {
        "success": True,
        "message": "User deleted successfully",
        "deleted_user": {
            "id": deleted_user.id,
            "username": deleted_user.username,
            "email": deleted_user.email
        }
    }


@router.get("/search/by-email", response_model=List[User], summary="Search Users by Email")
async def search_users_by_email(
    email: str = Query(..., description="Email to search for"),
    db: Session = Depends(get_db)
):
    """
    Search for users by email (partial match) in database
    """
    matching_users = user_repository.search_users_by_email(db, email=email)
    return matching_users
