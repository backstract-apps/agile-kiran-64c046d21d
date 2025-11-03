from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Parties(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    party_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParties(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    party_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[int]=None
    party_id: Optional[int]=None
    category_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    transaction_date: Optional[Any]=None
    is_settled: Optional[int]=None
    settlement_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[int]=None
    party_id: Optional[int]=None
    category_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    transaction_date: Optional[Any]=None
    is_settled: Optional[int]=None
    settlement_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParties(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    party_type: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[int]=None
    party_id: Optional[int]=None
    category_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    transaction_date: Optional[str]=None
    is_settled: Optional[int]=None
    settlement_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    party_id: Optional[int]=None
    category_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    transaction_date: Optional[str]=None
    is_settled: Optional[int]=None
    settlement_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPartiesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    party_type: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

