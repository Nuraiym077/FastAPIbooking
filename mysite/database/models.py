from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, Text, Boolean, DateTime
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime

class RoleChoices(str, PyEnum):
    owner = 'owner'
    client = 'client'

class  RoomChoices(str, PyEnum):
    стандарт = 'стандарт'
    семейный = 'семейный'
    одноместный = 'одноместный'
    люкс = 'люкс'

class RoomType(str, PyEnum):
    занят = 'занят'
    забронирован = 'забронирован'
    свободен = 'свободен'


class Country(Base):
    __tablename__ = "country"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(40), unique=True)
    country_image: Mapped[str] = mapped_column(String)
    city: Mapped[List['City']] = relationship(back_populates='countries', cascade="all, delete-orphan")
    hotel: Mapped[List['Hotel']] = relationship(back_populates='country', cascade="all, delete-orphan")

    def __str__(self):
        return self.country_name


class UserProfile(Base):
    __tablename__ = "profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(15))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String(15))
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, unique=True)
    avatar: Mapped[str] = mapped_column(String)
    user_role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today())
    reviews: Mapped[List['Review']] = relationship(back_populates='user',
                                                   cascade='all, delete-orphan')
    hotel: Mapped[List['Hotel']] = relationship(back_populates='users')
    booking: Mapped[List['Booking']] = relationship(back_populates='user_booking')
    refresh_tokens: Mapped[List['RefreshToken']] = relationship(back_populates='user_token', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = "refresh_token"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user_token: Mapped[UserProfile] = relationship(back_populates='refresh_tokens')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class City(Base):
    __tablename__ = "city"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(40))
    city_image: Mapped[str] = mapped_column(String)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('country.id'))
    countries: Mapped[Country] = relationship(back_populates='city')
    hotel: Mapped[List['Hotel']] = relationship(back_populates='city', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.city_name}'


class Service(Base):
    __tablename__ = "service"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(100))
    service_image: Mapped[str] = mapped_column(String)

    def __str__(self):
        return self.service_name


class Hotel(Base):
    __tablename__ = "hotel"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(100))
    street: Mapped[str] = mapped_column(String)
    postal_code: Mapped[int] = mapped_column(Integer)
    hotel_video: Mapped[str] = mapped_column(String)
    description: Mapped[Text] = mapped_column(Text)
    hotel_stars: Mapped[int] = mapped_column(Integer)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('profile.id'))
    users: Mapped[UserProfile] = relationship(back_populates='hotel')
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('country.id'))
    country: Mapped[Country] = relationship(back_populates='hotel')
    city_id: Mapped[int] = mapped_column(Integer, ForeignKey('city.id'))
    city: Mapped[City] = relationship(back_populates='hotel')
    hotel_image: Mapped[List['HotelImage']] = relationship(back_populates='hotel', cascade='all, delete-orphan')
    room: Mapped[List['Room']] = relationship(back_populates='hotel', cascade="all, delete-orphan")
    booking: Mapped[List['Booking']] = relationship(back_populates='hotels', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.hotel_name}, {self.country}, {self.city}'



class HotelImage(Base):
    __tablename__ = "hotel_image"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[str] = mapped_column(String)
    hotel_id: Mapped[int] = mapped_column(Integer, ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(back_populates='hotel_image')


class Room(Base):
    __tablename__ = "room"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_number: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomChoices] = mapped_column(Enum(RoomChoices))
    room_status: Mapped[RoomType] = mapped_column(Enum(RoomType))
    price: Mapped[int] = mapped_column(Integer)
    description: Mapped[Text] = mapped_column(Text)
    hotel_id: Mapped[int] = mapped_column(Integer, ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(back_populates='room')
    room_image: Mapped[List['RoomImage']] = relationship(back_populates='rooms',
                                                         cascade="all, delete-orphan")
    booking: Mapped[List['Booking']] = relationship(back_populates='room', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.room_number}, {self.hotel_id}'


class RoomImage(Base):
    __tablename__ = "room_image"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_image: Mapped[str] = mapped_column(String)
    room_id: Mapped[int] = mapped_column(Integer, ForeignKey('room.id'))
    rooms: Mapped[Room] = relationship(back_populates='room_image')


class Booking(Base):
    __tablename__ = "booking"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow())
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('profile.id'))
    user_booking: Mapped[UserProfile] = relationship(back_populates='booking')
    hotel_id: Mapped[int] = mapped_column(Integer, ForeignKey('hotel.id'))
    hotels: Mapped[Hotel] = relationship(back_populates='booking')
    room_id: Mapped[int] = mapped_column(Integer, ForeignKey('room.id'))
    room: Mapped[Room] = relationship(back_populates='booking')

    def __str__(self):
        return f'{self.user_id}, {self.hotel_id}, {self.room_id}'


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='reviews')
    text: Mapped[Text] = mapped_column(Text)
    stars: Mapped[int] = mapped_column(Integer)
    date: Mapped[date] = mapped_column(Date, default=date.today)

    def __str__(self):
        return f'{self.text}'





