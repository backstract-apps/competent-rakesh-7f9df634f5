from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    risk_profile: Optional[str]=None
    investment_horizon_years: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    risk_profile: Optional[str]=None
    investment_horizon_years: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FundManagers(BaseModel):
    manager_name: Optional[str]=None
    tenure_start_date: Optional[datetime.date]=None
    total_aum_managed: Optional[float]=None
    created_at: Optional[Any]=None


class ReadFundManagers(BaseModel):
    manager_name: Optional[str]=None
    tenure_start_date: Optional[datetime.date]=None
    total_aum_managed: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Schemes(BaseModel):
    fund_manager_id: Optional[int]=None
    isin: Optional[str]=None
    scheme_name: Optional[str]=None
    expense_ratio: Optional[float]=None
    scheme_type: Optional[str]=None
    is_direct_plan: Optional[int]=None
    created_at: Optional[Any]=None


class ReadSchemes(BaseModel):
    fund_manager_id: Optional[int]=None
    isin: Optional[str]=None
    scheme_name: Optional[str]=None
    expense_ratio: Optional[float]=None
    scheme_type: Optional[str]=None
    is_direct_plan: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PerformanceMetrics(BaseModel):
    scheme_id: Optional[int]=None
    date: Optional[datetime.date]=None
    nav: Optional[float]=None
    cagr_3yr: Optional[float]=None
    standard_deviation_5yr: Optional[float]=None
    sip_sentinel_score: Optional[int]=None
    updated_at: Optional[Any]=None


class ReadPerformanceMetrics(BaseModel):
    scheme_id: Optional[int]=None
    date: Optional[datetime.date]=None
    nav: Optional[float]=None
    cagr_3yr: Optional[float]=None
    standard_deviation_5yr: Optional[float]=None
    sip_sentinel_score: Optional[int]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WatchlistItems(BaseModel):
    user_id: int
    scheme_id: int
    added_on: Optional[Any]=None


class ReadWatchlistItems(BaseModel):
    user_id: int
    scheme_id: int
    added_on: Optional[Any]=None
    class Config:
        from_attributes = True


class SipGoals(BaseModel):
    user_id: Optional[int]=None
    goal_name: Optional[str]=None
    target_value: Optional[float]=None
    target_horizon_years: Optional[int]=None
    required_monthly_sip: Optional[float]=None
    created_at: Optional[Any]=None


class ReadSipGoals(BaseModel):
    user_id: Optional[int]=None
    goal_name: Optional[str]=None
    target_value: Optional[float]=None
    target_horizon_years: Optional[int]=None
    required_monthly_sip: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Alerts(BaseModel):
    user_id: Optional[int]=None
    scheme_id: Optional[int]=None
    alert_type: Optional[str]=None
    threshold_value: Optional[float]=None
    is_triggered: Optional[int]=None
    triggered_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadAlerts(BaseModel):
    user_id: Optional[int]=None
    scheme_id: Optional[int]=None
    alert_type: Optional[str]=None
    threshold_value: Optional[float]=None
    is_triggered: Optional[int]=None
    triggered_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    risk_profile: Optional[str]=None
    investment_horizon_years: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPerformanceMetrics(BaseModel):
    scheme_id: Optional[int]=None
    date: Optional[Any]=None
    nav: Optional[Any]=None
    cagr_3yr: Optional[Any]=None
    standard_deviation_5yr: Optional[Any]=None
    sip_sentinel_score: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPerformanceMetricsId(BaseModel):
    id: int = Field(...)
    scheme_id: Optional[int]=None
    date: Optional[Any]=None
    nav: Optional[Any]=None
    cagr_3yr: Optional[Any]=None
    standard_deviation_5yr: Optional[Any]=None
    sip_sentinel_score: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    scheme_id: Optional[int]=None
    alert_type: Optional[str]=None
    threshold_value: Optional[Any]=None
    is_triggered: Optional[int]=None
    triggered_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFundManagers(BaseModel):
    manager_name: Optional[str]=None
    tenure_start_date: Optional[Any]=None
    total_aum_managed: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFundManagersId(BaseModel):
    id: int = Field(...)
    manager_name: Optional[str]=None
    tenure_start_date: Optional[Any]=None
    total_aum_managed: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWatchlistItemsUserId(BaseModel):
    user_id: int = Field(...)
    scheme_id: int = Field(...)
    added_on: Optional[str]=None

    class Config:
        from_attributes = True



class PutSchemesId(BaseModel):
    id: int = Field(...)
    fund_manager_id: Optional[int]=None
    isin: Optional[str]=None
    scheme_name: Optional[str]=None
    expense_ratio: Optional[Any]=None
    scheme_type: Optional[str]=None
    is_direct_plan: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSipGoalsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    goal_name: Optional[str]=None
    target_value: Optional[Any]=None
    target_horizon_years: Optional[int]=None
    required_monthly_sip: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSipGoals(BaseModel):
    user_id: Optional[int]=None
    goal_name: Optional[str]=None
    target_value: Optional[Any]=None
    target_horizon_years: Optional[int]=None
    required_monthly_sip: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSchemes(BaseModel):
    fund_manager_id: Optional[int]=None
    isin: Optional[str]=None
    scheme_name: Optional[str]=None
    expense_ratio: Optional[Any]=None
    scheme_type: Optional[str]=None
    is_direct_plan: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWatchlistItems(BaseModel):
    user_id: int = Field(...)
    scheme_id: int = Field(...)
    added_on: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    risk_profile: Optional[str]=None
    investment_horizon_years: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlerts(BaseModel):
    user_id: Optional[int]=None
    scheme_id: Optional[int]=None
    alert_type: Optional[str]=None
    threshold_value: Optional[Any]=None
    is_triggered: Optional[int]=None
    triggered_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeletePerformanceMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_performance_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWatchlistItemsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_watchlist_items_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFundManagersIdQueryParams(BaseModel):
    """Query parameter validation for delete_fund_managers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWatchlistItemsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_watchlist_items_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetSchemesIdQueryParams(BaseModel):
    """Query parameter validation for get_schemes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPerformanceMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_performance_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSipGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sip_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSipGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_sip_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertsIdQueryParams(BaseModel):
    """Query parameter validation for get_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFundManagersIdQueryParams(BaseModel):
    """Query parameter validation for get_fund_managers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSchemesIdQueryParams(BaseModel):
    """Query parameter validation for delete_schemes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertsIdQueryParams(BaseModel):
    """Query parameter validation for delete_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
