from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class BillingRecords(BaseModel):
    subscription_id: int
    amount_due: float
    amount_paid: Optional[float]=None
    payment_status: str
    due_date_dt: Any
    paid_at_dt: Optional[Any]=None
    billing_month_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadBillingRecords(BaseModel):
    subscription_id: int
    amount_due: float
    amount_paid: Optional[float]=None
    payment_status: str
    due_date_dt: Any
    paid_at_dt: Optional[Any]=None
    billing_month_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Plans(BaseModel):
    name: str
    duration_days: int
    price: float
    speed_mbps: int
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlans(BaseModel):
    name: str
    duration_days: int
    price: float
    speed_mbps: int
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscribers(BaseModel):
    full_name: str
    phone_number: str
    email: Optional[str]=None
    address: str
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSubscribers(BaseModel):
    full_name: str
    phone_number: str
    email: Optional[str]=None
    address: str
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    subscriber_id: int
    plan_id: int
    start_date_dt: Any
    end_date_dt: Any
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    subscriber_id: int
    plan_id: int
    start_date_dt: Any
    end_date_dt: Any
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlans(BaseModel):
    name: str = Field(..., max_length=100)
    duration_days: int = Field(...)
    price: Any = Field(...)
    speed_mbps: int = Field(...)
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlansId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    duration_days: int = Field(...)
    price: Any = Field(...)
    speed_mbps: int = Field(...)
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscribers(BaseModel):
    full_name: str = Field(..., max_length=100)
    phone_number: str = Field(..., max_length=20)
    email: Optional[str]=None
    address: str = Field(..., max_length=255)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscribersId(BaseModel):
    id: str = Field(..., max_length=100)
    full_name: str = Field(..., max_length=100)
    phone_number: str = Field(..., max_length=20)
    email: Optional[str]=None
    address: str = Field(..., max_length=255)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    subscriber_id: Union[int, float] = Field(...)
    plan_id: Union[int, float] = Field(...)
    start_date_dt: str = Field(..., max_length=100)
    end_date_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBillingRecords(BaseModel):
    subscription_id: Union[int, float] = Field(...)
    amount_due: Any = Field(...)
    amount_paid: Optional[Any]=None
    payment_status: str = Field(..., max_length=20)
    due_date_dt: str = Field(..., max_length=100)
    paid_at_dt: Optional[str]=None
    billing_month_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBillingRecordsId(BaseModel):
    id: str = Field(..., max_length=100)
    subscription_id: Union[int, float] = Field(...)
    amount_due: Any = Field(...)
    amount_paid: Optional[Any]=None
    payment_status: str = Field(..., max_length=20)
    due_date_dt: str = Field(..., max_length=100)
    paid_at_dt: Optional[str]=None
    billing_month_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: str = Field(..., max_length=100)
    subscriber_id: Union[int, float] = Field(...)
    plan_id: Union[int, float] = Field(...)
    start_date_dt: str = Field(..., max_length=100)
    end_date_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBillingRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_billing_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for get_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBillingRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_billing_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
