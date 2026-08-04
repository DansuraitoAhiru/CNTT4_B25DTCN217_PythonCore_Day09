from pydantic import BaseModel, ConfigDict
from typing import Optional

class BookUpdate(BaseModel):
    title: Optional[str]
    author: Optional[str]
    price: Optional[float]
    quantity: Optional[int]

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    price: float
    quantity: int
    model_config = ConfigDict(from_attributes=True)