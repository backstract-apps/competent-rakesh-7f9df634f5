from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def delete_performance_metrics_id(db: Session, id: int):

    query = db.query(models.PerformanceMetrics)
    query = query.filter(and_(models.PerformanceMetrics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        performance_metrics_deleted = record_to_delete.to_dict()
    else:
        performance_metrics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_metrics_deleted": performance_metrics_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    risk_profile: str = raw_data.risk_profile
    investment_horizon_years: int = raw_data.investment_horizon_years
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "risk_profile": risk_profile,
            "password_hash": password_hash,
            "investment_horizon_years": investment_horizon_years,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def post_performance_metrics(
    db: Session, raw_data: schemas.PostPerformanceMetrics
):
    scheme_id: int = raw_data.scheme_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    nav: float = raw_data.nav
    cagr_3yr: float = raw_data.cagr_3yr
    standard_deviation_5yr: float = raw_data.standard_deviation_5yr
    sip_sentinel_score: int = raw_data.sip_sentinel_score
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "nav": nav,
        "date": date,
        "cagr_3yr": cagr_3yr,
        "scheme_id": scheme_id,
        "updated_at": updated_at,
        "sip_sentinel_score": sip_sentinel_score,
        "standard_deviation_5yr": standard_deviation_5yr,
    }
    new_performance_metrics = models.PerformanceMetrics(**record_to_be_added)
    db.add(new_performance_metrics)
    db.commit()
    db.refresh(new_performance_metrics)
    performance_metrics_inserted_record = new_performance_metrics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "performance_metrics_inserted_record": performance_metrics_inserted_record
        },
    }
    return res


async def delete_watchlist_items_user_id(db: Session, user_id: int):

    query = db.query(models.WatchlistItems)
    query = query.filter(and_(models.WatchlistItems.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        watchlist_items_deleted = record_to_delete.to_dict()
    else:
        watchlist_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlist_items_deleted": watchlist_items_deleted},
    }
    return res


async def put_performance_metrics_id(
    db: Session, raw_data: schemas.PutPerformanceMetricsId
):
    id: int = raw_data.id
    scheme_id: int = raw_data.scheme_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    nav: float = raw_data.nav
    cagr_3yr: float = raw_data.cagr_3yr
    standard_deviation_5yr: float = raw_data.standard_deviation_5yr
    sip_sentinel_score: int = raw_data.sip_sentinel_score
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.PerformanceMetrics)
    query = query.filter(and_(models.PerformanceMetrics.id == id))
    performance_metrics_edited_record = query.first()

    if performance_metrics_edited_record:
        for key, value in {
            "id": id,
            "nav": nav,
            "date": date,
            "cagr_3yr": cagr_3yr,
            "scheme_id": scheme_id,
            "updated_at": updated_at,
            "sip_sentinel_score": sip_sentinel_score,
            "standard_deviation_5yr": standard_deviation_5yr,
        }.items():
            setattr(performance_metrics_edited_record, key, value)

        db.commit()
        db.refresh(performance_metrics_edited_record)

        performance_metrics_edited_record = (
            performance_metrics_edited_record.to_dict()
            if hasattr(performance_metrics_edited_record, "to_dict")
            else vars(performance_metrics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "performance_metrics_edited_record": performance_metrics_edited_record
        },
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_schemes(db: Session):

    query = db.query(models.Schemes)

    schemes_all = query.all()
    schemes_all = (
        [new_data.to_dict() for new_data in schemes_all] if schemes_all else schemes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schemes_all": schemes_all},
    }
    return res


async def put_alerts_id(db: Session, raw_data: schemas.PutAlertsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    scheme_id: int = raw_data.scheme_id
    alert_type: str = raw_data.alert_type
    threshold_value: float = raw_data.threshold_value
    is_triggered: int = raw_data.is_triggered
    triggered_at: str = convert_to_datetime(raw_data.triggered_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))
    alerts_edited_record = query.first()

    if alerts_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "scheme_id": scheme_id,
            "alert_type": alert_type,
            "created_at": created_at,
            "is_triggered": is_triggered,
            "triggered_at": triggered_at,
            "threshold_value": threshold_value,
        }.items():
            setattr(alerts_edited_record, key, value)

        db.commit()
        db.refresh(alerts_edited_record)

        alerts_edited_record = (
            alerts_edited_record.to_dict()
            if hasattr(alerts_edited_record, "to_dict")
            else vars(alerts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_edited_record": alerts_edited_record},
    }
    return res


async def get_fund_managers(db: Session):

    query = db.query(models.FundManagers)

    fund_managers_all = query.all()
    fund_managers_all = (
        [new_data.to_dict() for new_data in fund_managers_all]
        if fund_managers_all
        else fund_managers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fund_managers_all": fund_managers_all},
    }
    return res


async def post_fund_managers(db: Session, raw_data: schemas.PostFundManagers):
    manager_name: str = raw_data.manager_name
    tenure_start_date: datetime.date = convert_to_datetime(raw_data.tenure_start_date)
    total_aum_managed: float = raw_data.total_aum_managed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "manager_name": manager_name,
        "tenure_start_date": tenure_start_date,
        "total_aum_managed": total_aum_managed,
    }
    new_fund_managers = models.FundManagers(**record_to_be_added)
    db.add(new_fund_managers)
    db.commit()
    db.refresh(new_fund_managers)
    fund_managers_inserted_record = new_fund_managers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fund_managers_inserted_record": fund_managers_inserted_record},
    }
    return res


async def put_fund_managers_id(db: Session, raw_data: schemas.PutFundManagersId):
    id: int = raw_data.id
    manager_name: str = raw_data.manager_name
    tenure_start_date: datetime.date = convert_to_datetime(raw_data.tenure_start_date)
    total_aum_managed: float = raw_data.total_aum_managed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.FundManagers)
    query = query.filter(and_(models.FundManagers.id == id))
    fund_managers_edited_record = query.first()

    if fund_managers_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "manager_name": manager_name,
            "tenure_start_date": tenure_start_date,
            "total_aum_managed": total_aum_managed,
        }.items():
            setattr(fund_managers_edited_record, key, value)

        db.commit()
        db.refresh(fund_managers_edited_record)

        fund_managers_edited_record = (
            fund_managers_edited_record.to_dict()
            if hasattr(fund_managers_edited_record, "to_dict")
            else vars(fund_managers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fund_managers_edited_record": fund_managers_edited_record},
    }
    return res


async def delete_fund_managers_id(db: Session, id: int):

    query = db.query(models.FundManagers)
    query = query.filter(and_(models.FundManagers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fund_managers_deleted = record_to_delete.to_dict()
    else:
        fund_managers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fund_managers_deleted": fund_managers_deleted},
    }
    return res


async def get_alerts(db: Session):

    query = db.query(models.Alerts)

    alerts_all = query.all()
    alerts_all = (
        [new_data.to_dict() for new_data in alerts_all] if alerts_all else alerts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_all": alerts_all},
    }
    return res


async def get_sip_goals(db: Session):

    query = db.query(models.SipGoals)

    sip_goals_all = query.all()
    sip_goals_all = (
        [new_data.to_dict() for new_data in sip_goals_all]
        if sip_goals_all
        else sip_goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sip_goals_all": sip_goals_all},
    }
    return res


async def get_watchlist_items(db: Session):

    query = db.query(models.WatchlistItems)

    watchlist_items_all = query.all()
    watchlist_items_all = (
        [new_data.to_dict() for new_data in watchlist_items_all]
        if watchlist_items_all
        else watchlist_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlist_items_all": watchlist_items_all},
    }
    return res


async def get_watchlist_items_user_id(db: Session, user_id: int):

    query = db.query(models.WatchlistItems)
    query = query.filter(and_(models.WatchlistItems.user_id == user_id))

    watchlist_items_one = query.first()

    watchlist_items_one = (
        (
            watchlist_items_one.to_dict()
            if hasattr(watchlist_items_one, "to_dict")
            else vars(watchlist_items_one)
        )
        if watchlist_items_one
        else watchlist_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlist_items_one": watchlist_items_one},
    }
    return res


async def put_watchlist_items_user_id(
    db: Session, raw_data: schemas.PutWatchlistItemsUserId
):
    user_id: int = raw_data.user_id
    scheme_id: int = raw_data.scheme_id
    added_on: str = raw_data.added_on

    query = db.query(models.WatchlistItems)
    query = query.filter(and_(models.WatchlistItems.user_id == user_id))
    watchlist_items_edited_record = query.first()

    if watchlist_items_edited_record:
        for key, value in {
            "user_id": user_id,
            "added_on": added_on,
            "scheme_id": scheme_id,
        }.items():
            setattr(watchlist_items_edited_record, key, value)

        db.commit()
        db.refresh(watchlist_items_edited_record)

        watchlist_items_edited_record = (
            watchlist_items_edited_record.to_dict()
            if hasattr(watchlist_items_edited_record, "to_dict")
            else vars(watchlist_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlist_items_edited_record": watchlist_items_edited_record},
    }
    return res


async def get_schemes_id(db: Session, id: int):

    query = db.query(models.Schemes)
    query = query.filter(and_(models.Schemes.id == id))

    schemes_one = query.first()

    schemes_one = (
        (
            schemes_one.to_dict()
            if hasattr(schemes_one, "to_dict")
            else vars(schemes_one)
        )
        if schemes_one
        else schemes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schemes_one": schemes_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_performance_metrics(db: Session):

    query = db.query(models.PerformanceMetrics)

    performance_metrics_all = query.all()
    performance_metrics_all = (
        [new_data.to_dict() for new_data in performance_metrics_all]
        if performance_metrics_all
        else performance_metrics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_metrics_all": performance_metrics_all},
    }
    return res


async def get_performance_metrics_id(db: Session, id: int):

    query = db.query(models.PerformanceMetrics)
    query = query.filter(and_(models.PerformanceMetrics.id == id))

    performance_metrics_one = query.first()

    performance_metrics_one = (
        (
            performance_metrics_one.to_dict()
            if hasattr(performance_metrics_one, "to_dict")
            else vars(performance_metrics_one)
        )
        if performance_metrics_one
        else performance_metrics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_metrics_one": performance_metrics_one},
    }
    return res


async def put_schemes_id(db: Session, raw_data: schemas.PutSchemesId):
    id: int = raw_data.id
    fund_manager_id: int = raw_data.fund_manager_id
    isin: str = raw_data.isin
    scheme_name: str = raw_data.scheme_name
    expense_ratio: float = raw_data.expense_ratio
    scheme_type: str = raw_data.scheme_type
    is_direct_plan: int = raw_data.is_direct_plan
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Schemes)
    query = query.filter(and_(models.Schemes.id == id))
    schemes_edited_record = query.first()

    if schemes_edited_record:
        for key, value in {
            "id": id,
            "isin": isin,
            "created_at": created_at,
            "scheme_name": scheme_name,
            "scheme_type": scheme_type,
            "expense_ratio": expense_ratio,
            "is_direct_plan": is_direct_plan,
            "fund_manager_id": fund_manager_id,
        }.items():
            setattr(schemes_edited_record, key, value)

        db.commit()
        db.refresh(schemes_edited_record)

        schemes_edited_record = (
            schemes_edited_record.to_dict()
            if hasattr(schemes_edited_record, "to_dict")
            else vars(schemes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schemes_edited_record": schemes_edited_record},
    }
    return res


async def put_sip_goals_id(db: Session, raw_data: schemas.PutSipGoalsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    goal_name: str = raw_data.goal_name
    target_value: float = raw_data.target_value
    target_horizon_years: int = raw_data.target_horizon_years
    required_monthly_sip: float = raw_data.required_monthly_sip
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.SipGoals)
    query = query.filter(and_(models.SipGoals.id == id))
    sip_goals_edited_record = query.first()

    if sip_goals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "goal_name": goal_name,
            "created_at": created_at,
            "target_value": target_value,
            "required_monthly_sip": required_monthly_sip,
            "target_horizon_years": target_horizon_years,
        }.items():
            setattr(sip_goals_edited_record, key, value)

        db.commit()
        db.refresh(sip_goals_edited_record)

        sip_goals_edited_record = (
            sip_goals_edited_record.to_dict()
            if hasattr(sip_goals_edited_record, "to_dict")
            else vars(sip_goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sip_goals_edited_record": sip_goals_edited_record},
    }
    return res


async def delete_sip_goals_id(db: Session, id: int):

    query = db.query(models.SipGoals)
    query = query.filter(and_(models.SipGoals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sip_goals_deleted = record_to_delete.to_dict()
    else:
        sip_goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sip_goals_deleted": sip_goals_deleted},
    }
    return res


async def get_sip_goals_id(db: Session, id: int):

    query = db.query(models.SipGoals)
    query = query.filter(and_(models.SipGoals.id == id))

    sip_goals_one = query.first()

    sip_goals_one = (
        (
            sip_goals_one.to_dict()
            if hasattr(sip_goals_one, "to_dict")
            else vars(sip_goals_one)
        )
        if sip_goals_one
        else sip_goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sip_goals_one": sip_goals_one},
    }
    return res


async def post_sip_goals(db: Session, raw_data: schemas.PostSipGoals):
    user_id: int = raw_data.user_id
    goal_name: str = raw_data.goal_name
    target_value: float = raw_data.target_value
    target_horizon_years: int = raw_data.target_horizon_years
    required_monthly_sip: float = raw_data.required_monthly_sip
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "goal_name": goal_name,
        "created_at": created_at,
        "target_value": target_value,
        "required_monthly_sip": required_monthly_sip,
        "target_horizon_years": target_horizon_years,
    }
    new_sip_goals = models.SipGoals(**record_to_be_added)
    db.add(new_sip_goals)
    db.commit()
    db.refresh(new_sip_goals)
    sip_goals_inserted_record = new_sip_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sip_goals_inserted_record": sip_goals_inserted_record},
    }
    return res


async def get_alerts_id(db: Session, id: int):

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))

    alerts_one = query.first()

    alerts_one = (
        (alerts_one.to_dict() if hasattr(alerts_one, "to_dict") else vars(alerts_one))
        if alerts_one
        else alerts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_one": alerts_one},
    }
    return res


async def post_schemes(db: Session, raw_data: schemas.PostSchemes):
    fund_manager_id: int = raw_data.fund_manager_id
    isin: str = raw_data.isin
    scheme_name: str = raw_data.scheme_name
    expense_ratio: float = raw_data.expense_ratio
    scheme_type: str = raw_data.scheme_type
    is_direct_plan: int = raw_data.is_direct_plan
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "isin": isin,
        "created_at": created_at,
        "scheme_name": scheme_name,
        "scheme_type": scheme_type,
        "expense_ratio": expense_ratio,
        "is_direct_plan": is_direct_plan,
        "fund_manager_id": fund_manager_id,
    }
    new_schemes = models.Schemes(**record_to_be_added)
    db.add(new_schemes)
    db.commit()
    db.refresh(new_schemes)
    schemes_inserted_record = new_schemes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schemes_inserted_record": schemes_inserted_record},
    }
    return res


async def post_watchlist_items(db: Session, raw_data: schemas.PostWatchlistItems):
    user_id: int = raw_data.user_id
    scheme_id: int = raw_data.scheme_id
    added_on: str = raw_data.added_on

    record_to_be_added = {
        "user_id": user_id,
        "added_on": added_on,
        "scheme_id": scheme_id,
    }
    new_watchlist_items = models.WatchlistItems(**record_to_be_added)
    db.add(new_watchlist_items)
    db.commit()
    db.refresh(new_watchlist_items)
    watchlist_items_inserted_record = new_watchlist_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlist_items_inserted_record": watchlist_items_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    risk_profile: str = raw_data.risk_profile
    investment_horizon_years: int = raw_data.investment_horizon_years
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "risk_profile": risk_profile,
        "password_hash": password_hash,
        "investment_horizon_years": investment_horizon_years,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_fund_managers_id(db: Session, id: int):

    query = db.query(models.FundManagers)
    query = query.filter(and_(models.FundManagers.id == id))

    fund_managers_one = query.first()

    fund_managers_one = (
        (
            fund_managers_one.to_dict()
            if hasattr(fund_managers_one, "to_dict")
            else vars(fund_managers_one)
        )
        if fund_managers_one
        else fund_managers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fund_managers_one": fund_managers_one},
    }
    return res


async def post_alerts(db: Session, raw_data: schemas.PostAlerts):
    user_id: int = raw_data.user_id
    scheme_id: int = raw_data.scheme_id
    alert_type: str = raw_data.alert_type
    threshold_value: float = raw_data.threshold_value
    is_triggered: int = raw_data.is_triggered
    triggered_at: str = convert_to_datetime(raw_data.triggered_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "scheme_id": scheme_id,
        "alert_type": alert_type,
        "created_at": created_at,
        "is_triggered": is_triggered,
        "triggered_at": triggered_at,
        "threshold_value": threshold_value,
    }
    new_alerts = models.Alerts(**record_to_be_added)
    db.add(new_alerts)
    db.commit()
    db.refresh(new_alerts)
    alerts_inserted_record = new_alerts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_inserted_record": alerts_inserted_record},
    }
    return res


async def delete_schemes_id(db: Session, id: int):

    query = db.query(models.Schemes)
    query = query.filter(and_(models.Schemes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        schemes_deleted = record_to_delete.to_dict()
    else:
        schemes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schemes_deleted": schemes_deleted},
    }
    return res


async def delete_alerts_id(db: Session, id: int):

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alerts_deleted = record_to_delete.to_dict()
    else:
        alerts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_deleted": alerts_deleted},
    }
    return res
