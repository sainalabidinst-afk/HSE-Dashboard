"""
SQLAlchemy Models for HSE Lightweight Platform.
Maps to simplified tables (11 core tables) using SQLite embedded database.
No schema prefix (SQLite compatible).
"""

from sqlalchemy import (
    Column, Integer, String, Date, DateTime, Boolean, Numeric,
    ForeignKey, Text, Index
)
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database_light import Base


class Site(Base):
    __tablename__ = "site"

    site_id = Column(String(20), primary_key=True)
    site_name = Column(String(200), nullable=False)
    site_type = Column(String(50))
    status = Column(String(20), default="Active")
    created_at = Column(DateTime, default=datetime.utcnow)


class Department(Base):
    __tablename__ = "department"

    dept_id = Column(String(20), primary_key=True)
    dept_name = Column(String(100), nullable=False)
    site_id = Column(String(20), ForeignKey("site.site_id"))
    created_at = Column(DateTime, default=datetime.utcnow)


class Employee(Base):
    __tablename__ = "employee"

    employee_id = Column(String(20), primary_key=True)
    full_name = Column(String(200), nullable=False)
    job_title = Column(String(100))
    dept_id = Column(String(20), ForeignKey("department.dept_id"))
    site_id = Column(String(20), ForeignKey("site.site_id"))
    created_at = Column(DateTime, default=datetime.utcnow)


class Contractor(Base):
    __tablename__ = "contractor"

    contractor_id = Column(String(20), primary_key=True)
    contractor_name = Column(String(200), nullable=False)
    risk_rating = Column(String(20), default="Medium")
    site_id = Column(String(20), ForeignKey("site.site_id"))
    created_at = Column(DateTime, default=datetime.utcnow)


class Equipment(Base):
    __tablename__ = "equipment"

    equipment_id = Column(String(50), primary_key=True)
    equipment_type = Column(String(100))
    current_site_id = Column(String(20), ForeignKey("site.site_id"))
    next_inspection = Column(Date)
    certification_expiry = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)


class Incident(Base):
    __tablename__ = "incident"

    incident_id = Column(String(30), primary_key=True)
    incident_type = Column(String(50))
    incident_category = Column(String(100))
    severity_class = Column(String(20))
    incident_location = Column(String(200))
    incident_date = Column(DateTime, default=datetime.utcnow)
    site_id = Column(String(20), ForeignKey("site.site_id"))
    dept_id = Column(String(20), ForeignKey("department.dept_id"))
    case_status = Column(String(20), default="Reported")
    root_cause = Column(Text)
    corrective_action = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class PTW(Base):
    __tablename__ = "ptw"

    ptw_id = Column(String(30), primary_key=True)
    ptw_type = Column(String(100))
    ptw_category = Column(String(50))
    site_id = Column(String(20), ForeignKey("site.site_id"))
    workstation = Column(String(200))
    start_at = Column(DateTime)
    end_at = Column(DateTime)
    ptw_status = Column(String(20), default="OPEN")
    issued_by = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)


class Training(Base):
    __tablename__ = "training"

    training_id = Column(String(30), primary_key=True)
    employee_id = Column(String(20), ForeignKey("employee.employee_id"))
    training_program = Column(String(200))
    training_date = Column(Date)
    expiry_date = Column(Date)
    status = Column(String(20), default="Pending")
    created_at = Column(DateTime, default=datetime.utcnow)


class Inspection(Base):
    __tablename__ = "inspection"

    inspection_id = Column(String(30), primary_key=True)
    equipment_id = Column(String(50), ForeignKey("equipment.equipment_id"))
    site_id = Column(String(20), ForeignKey("site.site_id"))
    inspection_date = Column(Date)
    result = Column(String(20))
    inspector = Column(String(100))
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class Observation(Base):
    __tablename__ = "observation"

    observation_id = Column(String(30), primary_key=True)
    site_id = Column(String(20), ForeignKey("site.site_id"))
    observation_date = Column(Date)
    type = Column(String(20))
    description = Column(Text)
    reporter = Column(String(100))
    status = Column(String(20), default="Open")
    created_at = Column(DateTime, default=datetime.utcnow)


class Environmental(Base):
    __tablename__ = "environmental"

    env_id = Column(String(30), primary_key=True)
    site_id = Column(String(20), ForeignKey("site.site_id"))
    parameter_name = Column(String(100))
    reading_value = Column(Numeric(15, 4))
    reading_date = Column(Date)
    threshold_value = Column(Numeric(15, 4))
    exceeded = Column(Boolean, default=False)
    monitoring_point = Column(String(200))
    created_at = Column(DateTime, default=datetime.utcnow)
