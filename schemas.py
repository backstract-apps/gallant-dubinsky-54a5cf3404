from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Products(BaseModel):
    name: str
    price: Any


class ReadProducts(BaseModel):
    name: str
    price: Any
    class Config:
        from_attributes = True


class ItemsSold(BaseModel):
    quantity: int
    price_per_item: int
    price: Optional[float]=None


class ReadItemsSold(BaseModel):
    quantity: int
    price_per_item: int
    price: Optional[float]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: str
    password: Optional[str]=None
    mobile_number: Optional[str]=None


class ReadUsers(BaseModel):
    name: str
    email: str
    password: Optional[str]=None
    mobile_number: Optional[str]=None
    class Config:
        from_attributes = True


class Qwqwqw(BaseModel):
    pass


class ReadQwqwqw(BaseModel):
    class Config:
        from_attributes = True


class Wqqwqw(BaseModel):
    pass


class ReadWqqwqw(BaseModel):
    class Config:
        from_attributes = True


class Asasasa(BaseModel):
    pass


class ReadAsasasa(BaseModel):
    class Config:
        from_attributes = True


class MyAuth(BaseModel):
    username: str
    address: str
    mobile_number: str
    password: str
    created_at: Optional[datetime.time]=None


class ReadMyAuth(BaseModel):
    username: str
    address: str
    mobile_number: str
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: Optional[datetime.time]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: Optional[datetime.time]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: Optional[str]=None
    mobile_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsersCopy(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: Optional[str]=None
    mobile_number: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: Optional[str]=None
    mobile_number: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdnbmQueryParams(BaseModel):
    """Query parameter validation for get_users_idnbm"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
