"""
CRUD operations for Item model
Database access layer for item operations
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate


def get_item(db: Session, item_id: int) -> Optional[Item]:
    """Get item by ID"""
    return db.query(Item).filter(Item.id == item_id).first()


def get_items(
    db: Session, 
    skip: int = 0, 
    limit: int = 100, 
    category: Optional[str] = None
) -> List[Item]:
    """Get list of items with optional category filter and pagination"""
    query = db.query(Item)
    
    if category:
        query = query.filter(Item.category == category)
    
    return query.offset(skip).limit(limit).all()


def create_item(db: Session, item: ItemCreate) -> Item:
    """Create a new item"""
    db_item = Item(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def update_item(db: Session, item_id: int, item_update: ItemUpdate) -> Optional[Item]:
    """Update existing item"""
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    
    update_data = item_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_item, field, value)
    
    db.commit()
    db.refresh(db_item)
    return db_item


def delete_item(db: Session, item_id: int) -> Optional[Item]:
    """Delete an item"""
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    
    db.delete(db_item)
    db.commit()
    return db_item


def update_item_quantity(db: Session, item_id: int, quantity: int) -> Optional[Item]:
    """Update only the quantity of an item"""
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    
    db_item.quantity = quantity
    db.commit()
    db.refresh(db_item)
    return db_item
