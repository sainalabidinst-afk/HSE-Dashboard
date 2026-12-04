"""
Pydantic schemas for HSE Lightweight Platform.
Request/response validation for 5 core modules.
"""

from pydantic import BaseModel, Field, ConfigDict
from datetime import date, datetime
from typing import Optional, List, Dict, Any


# =============================================
# MASTER TABLE SCHEMAS
# =============================================

class SiteBase(BaseModel):
    site_id: str
    site_name: str
    site_type: Optional[str] = None
    status: Optional[str] = "Active"


class SiteCreate(SiteBase):
    pass


class SiteResponse(SiteBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class DepartmentBase(BaseModel):
    dept_id: str
    dept_name: str
    site_id: Optional[str] = None


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class EmployeeBase(BaseModel):
    employee_id: str
    full_name: str
    job_title: Optional[str] = None
    dept_id: Optional[str] = None
    site_id: Optional[str] = None


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeResponse(EmployeeBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class ContractorBase(BaseModel):
    contractor_id: str
    contractor_name: str
    risk_rating: Optional[str] = "Medium"
    site_id: Optional[str] = None


class ContractorCreate(ContractorBase):
    pass


class ContractorResponse(ContractorBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class EquipmentBase(BaseModel):
    equipment_id: str
    equipment_type: Optional[str] = None
    current_site_id: Optional[str] = None
    next_inspection: Optional[date] = None
    certification_expiry: Optional[date] = None


class EquipmentCreate(EquipmentBase):
    pass


class EquipmentResponse(EquipmentBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


# =============================================
# TRANSACTION TABLE SCHEMAS
# =============================================

class IncidentBase(BaseModel):
    incident_id: str
    incident_type: Optional[str] = None
    incident_category: Optional[str] = None
    severity_class: Optional[str] = None
    incident_location: Optional[str] = None
    incident_date: Optional[datetime] = None
    site_id: Optional[str] = None
    dept_id: Optional[str] = None
    case_status: Optional[str] = "Reported"
    root_cause: Optional[str] = None
    corrective_action: Optional[str] = None


class IncidentCreate(IncidentBase):
    pass


class IncidentUpdate(BaseModel):
    incident_type: Optional[str] = None
    incident_category: Optional[str] = None
    severity_class: Optional[str] = None
    incident_location: Optional[str] = None
    case_status: Optional[str] = None
    root_cause: Optional[str] = None
    corrective_action: Optional[str] = None


class IncidentResponse(IncidentBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class PTWBase(BaseModel):
    ptw_id: str
    ptw_type: Optional[str] = None
    ptw_category: Optional[str] = None
    site_id: Optional[str] = None
    workstation: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    ptw_status: Optional[str] = "OPEN"
    issued_by: Optional[str] = None


class PTWCreate(PTWBase):
    pass


class PTWUpdate(BaseModel):
    ptw_type: Optional[str] = None
    ptw_category: Optional[str] = None
    workstation: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    ptw_status: Optional[str] = None
    issued_by: Optional[str] = None


class PTWResponse(PTWBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class TrainingBase(BaseModel):
    training_id: str
    employee_id: Optional[str] = None
    training_program: Optional[str] = None
    training_date: Optional[date] = None
    expiry_date: Optional[date] = None
    status: Optional[str] = "Pending"


class TrainingCreate(TrainingBase):
    pass


class TrainingUpdate(BaseModel):
    training_program: Optional[str] = None
    training_date: Optional[date] = None
    expiry_date: Optional[date] = None
    status: Optional[str] = None


class TrainingResponse(TrainingBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class InspectionBase(BaseModel):
    inspection_id: str
    equipment_id: Optional[str] = None
    site_id: Optional[str] = None
    inspection_date: Optional[date] = None
    result: Optional[str] = None
    inspector: Optional[str] = None
    notes: Optional[str] = None


class InspectionCreate(InspectionBase):
    pass


class InspectionUpdate(BaseModel):
    result: Optional[str] = None
    inspector: Optional[str] = None
    notes: Optional[str] = None


class InspectionResponse(InspectionBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class ObservationBase(BaseModel):
    observation_id: str
    site_id: Optional[str] = None
    observation_date: Optional[date] = None
    type: Optional[str] = None
    description: Optional[str] = None
    reporter: Optional[str] = None
    status: Optional[str] = "Open"


class ObservationCreate(ObservationBase):
    pass


class ObservationUpdate(BaseModel):
    type: Optional[str] = None
    description: Optional[str] = None
    reporter: Optional[str] = None
    status: Optional[str] = None


class ObservationResponse(ObservationBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class EnvironmentalBase(BaseModel):
    env_id: str
    site_id: Optional[str] = None
    parameter_name: Optional[str] = None
    reading_value: Optional[float] = None
    reading_date: Optional[date] = None
    threshold_value: Optional[float] = None
    exceeded: Optional[bool] = False
    monitoring_point: Optional[str] = None


class EnvironmentalCreate(EnvironmentalBase):
    pass


class EnvironmentalResponse(EnvironmentalBase):
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime


class EnvironmentalUpdate(BaseModel):
    parameter_name: Optional[str] = None
    reading_value: Optional[float] = None
    reading_date: Optional[date] = None
    threshold_value: Optional[float] = None
    exceeded: Optional[bool] = None
    monitoring_point: Optional[str] = None


# =============================================
# DASHBOARD / KPI SCHEMAS
# =============================================

class KPICard(BaseModel):
    label: str
    value: Any
    unit: str = ""
    status: str
    subtext: str = ""


class ExecutiveSummary(BaseModel):
    kpis: List[KPICard]
    generated_at: datetime
    period_days: int
    site_id: Optional[str] = None


class IncidentStats(BaseModel):
    total: int
    by_severity: Dict[str, int]
    by_category: Dict[str, int]
    fatality_count: int


class PTWStats(BaseModel):
    total_open: int
    total_closed: int
    violation_count: int


class TrainingStats(BaseModel):
    total: int
    expired: int
    pending: int
    compliance_percent: float


class EnvironmentalStats(BaseModel):
    total_readings: int
    exceedances: int
    by_parameter: Dict[str, int]
