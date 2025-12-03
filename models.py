from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    risk_profile = Column(String, primary_key=False )
    investment_horizon_years = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class FundManagers(Base):
    __tablename__ = 'fund_managers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    manager_name = Column(String, primary_key=False )
    tenure_start_date = Column(Date, primary_key=False )
    total_aum_managed = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Schemes(Base):
    __tablename__ = 'schemes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    fund_manager_id = Column(Integer, primary_key=False )
    isin = Column(String, primary_key=False )
    scheme_name = Column(String, primary_key=False )
    expense_ratio = Column(Float, primary_key=False )
    scheme_type = Column(String, primary_key=False )
    is_direct_plan = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class PerformanceMetrics(Base):
    __tablename__ = 'performance_metrics'
    id = Column(Integer, primary_key=True, autoincrement=True )
    scheme_id = Column(Integer, primary_key=False )
    date = Column(Date, primary_key=False )
    nav = Column(Float, primary_key=False )
    cagr_3yr = Column(Float, primary_key=False )
    standard_deviation_5yr = Column(Float, primary_key=False )
    sip_sentinel_score = Column(Integer, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class WatchlistItems(Base):
    __tablename__ = 'watchlist_items'
    user_id = Column(Integer, primary_key=True )
    scheme_id = Column(Integer, primary_key=True )
    added_on = Column(DateTime, primary_key=False )


class SipGoals(Base):
    __tablename__ = 'sip_goals'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    goal_name = Column(String, primary_key=False )
    target_value = Column(Float, primary_key=False )
    target_horizon_years = Column(Integer, primary_key=False )
    required_monthly_sip = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Alerts(Base):
    __tablename__ = 'alerts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    scheme_id = Column(Integer, primary_key=False )
    alert_type = Column(String, primary_key=False )
    threshold_value = Column(Float, primary_key=False )
    is_triggered = Column(Integer, primary_key=False )
    triggered_at = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


