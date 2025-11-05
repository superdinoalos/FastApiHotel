from sqlalchemy import String, Integer, ForeignKey, Text, Date, DateTime, Enum

from sqlalchemy.orm import Mapped, mapped_column, relationship, declarative_base
from typing import Optional, List
from datetime import datetime
from enum import Enum as PyEnum

Base = declarative_base()


class RoleChoices(str, PyEnum):
    client = "client"
    owner = "owner"


class RoomStatusChoices(str, PyEnum):
    free = "free"
    booked = "booked"
    occupied = "occupied"


class RoomTypeChoices(str, PyEnum):
    lux = "lux"
    half_lux = "half_lux"
    double = "double"
    single = "single"


class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_name: Mapped[str] = mapped_column(String(32), unique=True)

    users: Mapped[List["UserProfile"]] = relationship("UserProfile", back_populates="country")
    hotels: Mapped[List["Hotel"]] = relationship("Hotel", back_populates="country")


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    first_name: Mapped[Optional[str]] = mapped_column(String(32))
    last_name: Mapped[Optional[str]] = mapped_column(String(32))
    password: Mapped[str] = mapped_column(String)
    email: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    user_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey("countries.id"))
    country: Mapped[Optional["Country"]] = relationship("Country", back_populates="users")

    hotels: Mapped[List["Hotel"]] = relationship("Hotel", back_populates="owner")
    bookings: Mapped[List["Booking"]] = relationship("Booking", back_populates="user")
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="user")


class City(Base):
    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    city_name: Mapped[str] = mapped_column(String(32), unique=True)

    hotels: Mapped[List["Hotel"]] = relationship("Hotel", back_populates="city")


class Hotel(Base):
    __tablename__ = "hotels"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(64))
    hotel_stars: Mapped[int] = mapped_column(Integer)
    street: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)

    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id"))
    country_id: Mapped[int] = mapped_column(ForeignKey("countries.id"))
    owner_id: Mapped[int] = mapped_column(ForeignKey("user_profiles.id"))

    city: Mapped["City"] = relationship("City", back_populates="hotels")
    country: Mapped["Country"] = relationship("Country", back_populates="hotels")
    owner: Mapped["UserProfile"] = relationship("UserProfile", back_populates="hotels")

    services: Mapped[List["Service"]] = relationship("Service", back_populates="hotel", cascade="all, delete-orphan")
    hotel_images: Mapped[List["HotelImage"]] = relationship("HotelImage", back_populates="hotel", cascade="all, delete-orphan")
    rooms: Mapped[List["Room"]] = relationship("Room", back_populates="hotel", cascade="all, delete-orphan")
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="hotel", cascade="all, delete-orphan")
    bookings: Mapped[List["Booking"]] = relationship("Booking", back_populates="hotel")


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_logo: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    service_name: Mapped[str] = mapped_column(String(64))

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    hotel: Mapped["Hotel"] = relationship("Hotel", back_populates="services")


class HotelImage(Base):
    __tablename__ = "hotel_images"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    hotel: Mapped["Hotel"] = relationship("Hotel", back_populates="hotel_images")


class Room(Base):
    __tablename__ = "rooms"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_number: Mapped[int] = mapped_column(Integer)
    room_status: Mapped[RoomStatusChoices] = mapped_column(Enum(RoomStatusChoices), default=RoomStatusChoices.free)
    room_type: Mapped[RoomTypeChoices] = mapped_column(Enum(RoomTypeChoices))
    description: Mapped[str] = mapped_column(Text)
    price: Mapped[int] = mapped_column(Integer)

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    hotel: Mapped["Hotel"] = relationship("Hotel", back_populates="rooms")

    room_images: Mapped[List["RoomImage"]] = relationship("RoomImage", back_populates="room", cascade="all, delete-orphan")
    bookings: Mapped[List["Booking"]] = relationship("Booking", back_populates="room")


class RoomImage(Base):
    __tablename__ = "room_images"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id"))
    room: Mapped["Room"] = relationship("Room", back_populates="room_images")


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    check_in: Mapped[datetime] = mapped_column(Date)
    check_out: Mapped[datetime] = mapped_column(Date)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("user_profiles.id"))

    hotel: Mapped["Hotel"] = relationship("Hotel", back_populates="bookings")
    room: Mapped["Room"] = relationship("Room", back_populates="bookings")
    user: Mapped["UserProfile"] = relationship("UserProfile", back_populates="bookings")


class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    stars: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("user_profiles.id"))

    hotel: Mapped["Hotel"] = relationship("Hotel", back_populates="reviews")
    user: Mapped["UserProfile"] = relationship("UserProfile", back_populates="reviews")
