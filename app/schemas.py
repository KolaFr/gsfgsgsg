from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CreateAdvertisementRequest(BaseModel):
    title: str = Field(..., max_length=300)
    description: Optional[str] = Field(None, max_length=5000)
    price: float = Field(..., ge=0)
    author: str = Field(..., max_length=200)

class CreateAdvertisementResponse(BaseModel):
    id: int

class GetAdvertisementResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    price: float
    author: str
    created_at: Optional[str] = None

class UpdateAdvertisementRequest(BaseModel):
    title: Optional[str] = Field(None, max_length=300)
    description: Optional[str] = Field(None, max_length=5000)
    price: Optional[float] = Field(None, ge=0)
    author: Optional[str] = Field(None, max_length=200)

class UpdateAdvertisementResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    price: float
    author: str
    created_at: Optional[str] = None

class OKResponse(BaseModel):
    status: str = 'ok'
