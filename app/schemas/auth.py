"""
Authentication schemas
Pydantic models for authentication requests and responses
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict


class LoginRequest(BaseModel):
    """Login request schema"""
    username: str = Field(..., min_length=3, max_length=50, description="Username or email")
    password: str = Field(..., min_length=6, description="User password")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "username": "admin",
                    "password": "admin123"
                }
            ]
        }
    }


class LoginResponse(BaseModel):
    """Login response schema"""
    success: bool = Field(..., description="Whether login was successful")
    message: str = Field(..., description="Response message")
    token: str = Field(..., description="JWT access token")
    user: Dict = Field(..., description="User information")


class TokenResponse(BaseModel):
    """Token response schema"""
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")
    expires_in: int = Field(..., description="Token expiration time in seconds")
