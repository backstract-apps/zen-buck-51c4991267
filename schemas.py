from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppUserAnalytics(BaseModel):
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any


class ReadAppUserAnalytics(BaseModel):
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Flights(BaseModel):
    flight_number: Optional[str]=None
    origin_iata: Optional[str]=None
    destination_iata: Optional[str]=None
    departure_dt: Optional[Any]=None
    price: Optional[str]=None


class ReadFlights(BaseModel):
    flight_number: Optional[str]=None
    origin_iata: Optional[str]=None
    destination_iata: Optional[str]=None
    departure_dt: Optional[Any]=None
    price: Optional[str]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    amount: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    amount: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    passport_number: Optional[str]=None
    miles_balance: Optional[Union[int, float]]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    passport_number: Optional[str]=None
    miles_balance: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFlights(BaseModel):
    flight_number: Optional[str]=None
    origin_iata: Optional[str]=None
    destination_iata: Optional[str]=None
    departure_dt: Optional[str]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFlightsId(BaseModel):
    id: Union[int, float] = Field(...)
    flight_number: Optional[str]=None
    origin_iata: Optional[str]=None
    destination_iata: Optional[str]=None
    departure_dt: Optional[str]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    passport_number: Optional[str]=None
    miles_balance: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    passport_number: Optional[str]=None
    miles_balance: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFlightsIdQueryParams(BaseModel):
    """Query parameter validation for get_flights_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFlightsIdQueryParams(BaseModel):
    """Query parameter validation for delete_flights_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
