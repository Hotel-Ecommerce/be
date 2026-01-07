"""
Item schemas
Pydantic models for item/product-related requests and responses
"""
from pydantic import BaseModel, Field
from typing import Optional


class ItemBase(BaseModel):
    """Base item schema with common attributes"""
    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    description: Optional[str] = Field(None, max_length=500, description="Item description")
    price: float = Field(..., gt=0, description="Item price")
    quantity: int = Field(..., ge=0, description="Available quantity")
    category: str = Field(..., max_length=50, description="Item category")


class ItemCreate(ItemBase):
    """Schema for creating a new item"""
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Laptop",
                    "description": "High-performance laptop for developers",
                    "price": 1299.99,
                    "quantity": 10,
                    "category": "Electronics"
                }
            ]
        }
    }


class ItemUpdate(BaseModel):
    """Schema for updating item information"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, ge=0)
    category: Optional[str] = Field(None, max_length=50)


class Item(ItemBase):
    """Schema for item response"""
    id: int = Field(..., description="Item ID")
    
    model_config = {
        "from_attributes": True,
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "name": "Laptop",
                    "description": "High-performance laptop",
                    "price": 1299.99,
                    "quantity": 10,
                    "category": "Electronics"
                }
            ]
        }
    }


class ItemResponse(BaseModel):
    """Wrapper response for item operations"""
    success: bool = Field(..., description="Operation success status")
    message: str = Field(..., description="Response message")
    data: Item = Field(..., description="Item data")
