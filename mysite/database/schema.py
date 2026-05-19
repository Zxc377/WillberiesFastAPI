from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoise
from datetime import date, datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]



class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoise
    date_registered: date


class UserLoginSchema(BaseModel):
    username: str
    password: str



class CategoryInputSchema(BaseModel):
    category_name: str
    category_image: str




class CategoryOutSchema(BaseModel):
    id: int
    category_name: str
    category_image: str


class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int


class SubCategoryInputSchema(BaseModel):
    subcategory_name: str
    category_id: int


class ProductOutSchema(BaseModel):
    id: int
    product_name: str
    price: int
    description: str
    video: Optional[str]
    product_type: bool
    created_date: datetime


class ProductInputSchema(BaseModel):
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool
    created_date: datetime


class ProductImageOutSchema(BaseModel):
    image: str
    product_id: int



class ProductImageInputSchema(BaseModel):
    id: int
    image: str
    product_id: int


class Review(BaseModel):
    id: int
    user_id: int
    product_id: int
    text: str
    stars: int
    created_date: date
