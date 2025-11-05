# schemas.py
from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel
from models import RoleChoices, RoomStatusChoices, RoomTypeChoices



class CountrySchema(BaseModel):
    id: int
    country_image: Optional[str]
    country_name: str

    class Config:
        from_attributes = True



class UserProfileSchema(BaseModel):
    id: int
    username: str
    first_name: Optional[str]
    last_name: Optional[str]
    email: Optional[str]
    role: RoleChoices
    user_image: Optional[str]
    phone_number: Optional[str]
    create_date: Optional[datetime]
    country_id: Optional[int]

    class Config:
        from_attributes = True



class CitySchema(BaseModel):
    id: int
    city_image: Optional[str]
    city_name: str

    class Config:
        from_attributes = True



class HotelSchema(BaseModel):
    id: int
    hotel_name: str
    hotel_stars: int
    street: str
    description: str
    city_id: int
    country_id: int
    owner_id: int

    class Config:
        from_attributes = True



class ServiceSchema(BaseModel):
    id: int
    service_logo: Optional[str]
    service_name: str
    hotel_id: int

    class Config:
        from_attributes = True



class HotelImageSchema(BaseModel):
    id: int
    hotel_image: Optional[str]
    hotel_id: int

    class Config:
        from_attributes = True



class RoomSchema(BaseModel):
    id: int
    room_number: int
    room_status: RoomStatusChoices
    room_type: RoomTypeChoices
    description: str
    price: int
    hotel_id: int

    class Config:
        from_attributes = True



class RoomImageSchema(BaseModel):
    id: int
    room_image: Optional[str]
    room_id: int

    class Config:
        from_attributes = True



class BookingSchema(BaseModel):
    id: int
    check_in: date
    check_out: date
    create_date: Optional[datetime]
    hotel_id: int
    room_id: int
    user_id: int

    class Config:
        from_attributes = True



class ReviewSchema(BaseModel):
    id: int
    stars: int
    comment: Optional[str]
    created_date: Optional[datetime]
    hotel_id: int
    user_id: int

    class Config:
        from_attributes = True
