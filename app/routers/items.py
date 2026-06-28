from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import crud, schemas, database

router = APIRouter(prefix="/api/v1/items", tags=["Items Domain Model"])

@router.post("/", response_model=schemas.ItemResponse, status_code=status.HTTP_201_CREATED)
def create_new_item(item: schemas.ItemCreate, db: Session = Depends(database.get_db)):
    """Executes a resource allocation pipeline mapping payloads cleanly."""
    return crud.create_item(db=db, item=item)

@router.get("/", response_model=List[schemas.ItemResponse])
def read_all_items(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Exposes paginated query mechanisms."""
    return crud.get_items(db, skip=skip, limit=limit)

@router.get("/{item_id}", response_model=schemas.ItemResponse)
def read_single_item(item_id: int, db: Session = Depends(database.get_db)):
    """Verifies targeted entity persistence boundaries dynamically."""
    db_item = crud.get_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Requested Item context not found")
    return db_item

@router.put("/{item_id}", response_model=schemas.ItemResponse)
def modify_existing_item(item_id: int, item: schemas.ItemUpdate, db: Session = Depends(database.get_db)):
    """Applies patch mutations across entity tracking attributes."""
    db_item = crud.update_item(db, item_id=item_id, item_data=item)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Targeted modification identifier context missing")
    return db_item

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def purge_item_record(item_id: int, db: Session = Depends(database.get_db)):
    """Destroys a specified object permanently from persistence layers."""
    db_item = crud.delete_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Targeted deletion tracking context missing")
    return