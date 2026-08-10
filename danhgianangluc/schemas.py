from typing import Optional, Any
from pydantic import BaseModel, Field

class APIResponse(BaseModel):
    statusCode: int
    error: Optional[str] = None
    message: str
    data: Optional[Any] = None

class CategoryBase(BaseModel):
    name: str = Field(..., max_length=50)

class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    product_code: str = Field(..., min_length=4, max_length=10)
    price: float = Field(..., gt=0)
    category_id: int

class ProductResponse(BaseModel):
    id: int
    product_code: str
    price: float
    category_id: int
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True