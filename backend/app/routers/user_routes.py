from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.models.user_model import User
from app.schemas.user_schemas import UserCreate, UserResponse, UserLogin, AuthResponse, UserUpdate
from app.utils.create_token import create_access_token
from app.middlewares.auth import get_current_user, get_admin_user
import bcrypt

router = APIRouter(prefix="/users", tags=["Users"])

# Create User
@router.post("/", response_model=AuthResponse)
async def create_user(payload: UserCreate):
    # Check if user already exists
    existing_user = await User.find_one(User.email == payload.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )
    
    # Create user
    user = User(
        username=payload.username,
        email=payload.email,
    )
    user.set_password(payload.password)
    await user.create()
    
    # Create token
    token = create_access_token({"user_id": str(user.id)})
    
    return AuthResponse(
        token=token,
        user=UserResponse(
            id=str(user.id),
            username=user.username,
            email=user.email,
            isAdmin=user.isAdmin,
            createdAt=user.createdAt
        )
    )

# Login User
@router.post("/login", response_model=AuthResponse)
async def login_user(payload: UserLogin):
    user = await User.find_one(User.email == payload.email)
    if not user or not user.check_password(payload.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    token = create_access_token({"user_id": str(user.id)})
    
    return AuthResponse(
        token=token,
        user=UserResponse(
            id=str(user.id),
            username=user.username,
            email=user.email,
            isAdmin=user.isAdmin,
            createdAt=user.createdAt
        )
    )

# Get All Users (Admin only)
@router.get("/", response_model=List[UserResponse], dependencies=[Depends(get_admin_user)])
async def get_all_users():
    users = await User.find_all().to_list()
    return [
        UserResponse(
            id=str(user.id),
            username=user.username,
            email=user.email,
            isAdmin=user.isAdmin,
            createdAt=user.createdAt
        ) for user in users
    ]

# Get Current Profile
@router.get("/profile", response_model=UserResponse)
async def get_profile(current_user: User = Depends(get_current_user)):
    return UserResponse(
        id=str(current_user.id),
        username=current_user.username,
        email=current_user.email,
        isAdmin=current_user.isAdmin,
        createdAt=current_user.createdAt
    )

# Update Current Profile
@router.put("/profile", response_model=UserResponse)
async def update_profile(update: UserUpdate, current_user: User = Depends(get_current_user)):
    update_data = update.dict(exclude_unset=True)
    
    if "password" in update_data:
        current_user.set_password(update_data["password"])
        del update_data["password"]
    
    for field, value in update_data.items():
        setattr(current_user, field, value)
    
    await current_user.save()
    
    return UserResponse(
        id=str(current_user.id),
        username=current_user.username,
        email=current_user.email,
        isAdmin=current_user.isAdmin,
        createdAt=current_user.createdAt
    )

# Delete User by ID (Admin only)
@router.delete("/{id}", dependencies=[Depends(get_admin_user)])
async def delete_user(id: str):
    user = await User.get(id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if user.isAdmin:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete admin user"
        )
    
    await user.delete()
    return {"message": "User removed"}

# Get User by ID (Admin only)
@router.get("/{id}", response_model=UserResponse, dependencies=[Depends(get_admin_user)])
async def get_user(id: str):
    user = await User.get(id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=str(user.id),
        username=user.username,
        email=user.email,
        isAdmin=user.isAdmin,
        createdAt=user.createdAt
    )