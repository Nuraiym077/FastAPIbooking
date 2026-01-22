from pydantic import BaseModel, EmailStr
from datetime import date, datetime
from typing import Optional, Text
from .models import RoleChoices, RoomChoices, RoomType

class CountryInputSchema(BaseModel):
    country_name: str
    country_image: str

class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    avatar: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    avatar: str
    user_role: RoleChoices
    date_registered: date


class UserProfileLogin(BaseModel):
    username: str
    password: str


class CityInputSchema(BaseModel):
    city_name: str
    city_image: str
    country_id: int

class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: int


class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str

class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class HotelInputSchema(BaseModel):
    hotel_name: str
    street: str
    postal_code: int
    hotel_video: str
    description: Text
    user_id: int
    country_id: int
    city_id: int
    owner_id: int

class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    street: str
    postal_code: int
    hotel_video: str
    description: Text
    hotel_stars: int
    user_id: int
    country_id: int
    city_id: int
    owner_id: int


class HotelImageInputSchema(BaseModel):
    hotel_image: str
    hotel_id: int

class HotelImageOutSchema(BaseModel):
    id: int
    hotel_image: str
    hotel_id: int


class RoomInputSchema(BaseModel):
    room_number: int
    room_type: RoomChoices
    room_status: RoomType
    price: int
    description: Text
    hotel_id: int

class RoomOutSchema(BaseModel):
    id: int
    room_number: int
    room_type: RoomChoices
    room_status: RoomType
    price: int
    description: Text
    hotel_id: int


class RoomImageInputSchema(BaseModel):
    room_image: str
    room_id: int

class RoomImageOutSchema(BaseModel):
    id: int
    room_image: str
    room_id: int


class BookingInputSchema(BaseModel):
    check_in: date
    check_out: Optional[date]
    user_id: int
    hotel_id: int
    room_id: int

class BookingOutSchema(BaseModel):
    id: int
    check_in: date
    check_out: Optional[date]
    created_date: datetime
    user_id: int
    hotel_id: int
    room_id: int


class ReviewInputSchema(BaseModel):
    user_id: int
    text: Text
    stars: int


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    text: Text
    stars: int
    date: date
