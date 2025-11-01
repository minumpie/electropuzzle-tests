from pydantic import BaseModel, Field
from src.methods.fakers import random_number


class AddToCartRequest(BaseModel):
    """Данные запроса для добавления в корзину"""
    quantity: int = Field(default_factory=random_number, description="Количество товара")
