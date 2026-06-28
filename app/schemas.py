from pydantic import BaseModel, Field
from typing import Optional

class ItemBase(BaseModel):
    """Shared baseline schema parameters for data structural evaluation."""
    title: str = Field(..., min_length=1, max_length=100, description="The distinct name of the record")
    description: Optional[str] = Field(None, max_length=500, description="Detailed text annotation")

class ItemCreate(ItemBase):
    """Validation schema mapped to incoming POST mutation request payloads."""
    pass

class ItemUpdate(BaseModel):
    """Validation schema mapped to incoming PUT modification request payloads."""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    is_active: Optional[bool] = Field(None)

class ItemResponse(ItemBase):
    """Data serialization template mapping outbound database queries safely into serialized client JSON."""
    id: int
    is_active: bool

    class Config:
        # Enforces Pydantic to read standard ORM objects dynamically instead of standard dict lookups
        from_attributes = True