"""
Items management endpoints
CRUD operations for items with MySQL database
"""
from fastapi import APIRouter, HTTPException, status, Query, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.schemas.item import Item, ItemCreate, ItemUpdate, ItemResponse
from app.repository import item_repository

router = APIRouter()


@router.get("/", response_model=List[Item], summary="Get All Items")
async def get_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of items to return"),
    category: Optional[str] = Query(None, description="Filter by category"),
    db: Session = Depends(get_db)
):
    """
    Retrieve a list of items with optional filtering and pagination from MySQL database
    
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    - **category**: Optional category filter
    """
    items = item_repository.get_items(db, skip=skip, limit=limit, category=category)
    return items


@router.get("/{item_id}", response_model=Item, summary="Get Item by ID")
async def get_item(item_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific item by ID from database
    
    - **item_id**: The ID of the item to retrieve
    """
    item = item_repository.get_item(db, item_id=item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID {item_id} not found"
        )
    return item


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED, summary="Create New Item")
async def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    """
    Create a new item in database
    
    - **name**: Item name
    - **description**: Item description
    - **price**: Item price
    - **quantity**: Available quantity
    - **category**: Item category
    """
    new_item = item_repository.create_item(db=db, item=item)
    
    return ItemResponse(
        success=True,
        message="Item created successfully",
        data=Item(
            id=new_item.id,
            name=new_item.name,
            description=new_item.description,
            price=new_item.price,
            quantity=new_item.quantity,
            category=new_item.category
        )
    )


@router.put("/{item_id}", response_model=Item, summary="Update Item")
async def update_item(
    item_id: int,
    item_update: ItemUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing item in database
    
    - **item_id**: The ID of the item to update
    """
    updated_item = item_repository.update_item(db, item_id=item_id, item_update=item_update)
    if not updated_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID {item_id} not found"
        )
    
    return updated_item


@router.delete("/{item_id}", summary="Delete Item")
async def delete_item(item_id: int, db: Session = Depends(get_db)):
    """
    Delete an item by ID from database
    
    - **item_id**: The ID of the item to delete
    """
    deleted_item = item_repository.delete_item(db, item_id=item_id)
    if not deleted_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID {item_id} not found"
        )
    
    return {
        "success": True,
        "message": "Item deleted successfully",
        "deleted_item": {
            "id": deleted_item.id,
            "name": deleted_item.name,
            "price": deleted_item.price
        }
    }


@router.patch("/{item_id}/quantity", response_model=Item, summary="Update Item Quantity")
async def update_item_quantity(
    item_id: int,
    quantity: int = Query(..., ge=0, description="New quantity"),
    db: Session = Depends(get_db)
):
    """
    Update only the quantity of an item in database
    
    - **item_id**: The ID of the item
    - **quantity**: New quantity value
    """
    updated_item = item_repository.update_item_quantity(db, item_id=item_id, quantity=quantity)
    if not updated_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID {item_id} not found"
        )
    
    return updated_item
