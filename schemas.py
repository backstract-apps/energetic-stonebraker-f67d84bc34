from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[float]=None
    height_cm: Optional[float]=None
    target_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[float]=None
    height_cm: Optional[float]=None
    target_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fats_g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fats_g: Optional[float]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    plan_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    plan_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    quantity_g: Optional[float]=None
    log_date_dt: Optional[Any]=None
    water_ml: Optional[Union[int, float]]=None


class ReadDailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    quantity_g: Optional[float]=None
    log_date_dt: Optional[Any]=None
    water_ml: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    plan_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    plan_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[Any]=None
    height_cm: Optional[Any]=None
    target_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    weight_kg: Optional[Any]=None
    height_cm: Optional[Any]=None
    target_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    quantity_g: Optional[Any]=None
    log_date_dt: Optional[str]=None
    water_ml: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    quantity_g: Optional[Any]=None
    log_date_dt: Optional[str]=None
    water_ml: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fats_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fats_g: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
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


class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
