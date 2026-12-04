"""
FastAPI controllers for HSE Lightweight Platform MVP.
Routes for 5 core modules and executive dashboard.
"""

from datetime import date, datetime
from typing import Optional, List, Dict

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database_light import get_db
from app.utils.lightweight_auth import get_current_user, require_permission
from app.schemas import (
    SiteCreate, SiteResponse,
    DepartmentCreate, DepartmentResponse,
    EmployeeCreate, EmployeeResponse,
    ContractorCreate, ContractorResponse,
    EquipmentCreate, EquipmentResponse,
    IncidentCreate, IncidentUpdate, IncidentResponse,
    PTWCreate, PTWUpdate, PTWResponse,
    TrainingCreate, TrainingUpdate, TrainingResponse,
    InspectionCreate, InspectionUpdate, InspectionResponse,
    ObservationCreate, ObservationUpdate, ObservationResponse,
    EnvironmentalCreate, EnvironmentalUpdate, EnvironmentalResponse,
    KPICard, ExecutiveSummary,
)
from app.services.lightweight import (
    SiteService, DepartmentService, EmployeeService,
    ContractorService, EquipmentService,
    IncidentService, PTWService, TrainingService,
    InspectionService, ObservationService, EnvironmentalService,
    ExecutiveDashboardService
)

router = APIRouter(prefix="/lightweight", tags=["Lightweight HSE MVP"])


# =============================================
# SITE MANAGEMENT
# =============================================

site_router = APIRouter(prefix="/sites", tags=["Site Management"])


@site_router.get("", response_model=List[SiteResponse], tags=["Site Management"])
async def list_sites(
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = SiteService(db)
    return service.list_sites()


@site_router.post("", response_model=SiteResponse, status_code=status.HTTP_201_CREATED, tags=["Site Management"])
async def create_site(
    data: SiteCreate,
    current_user: Dict = Depends(require_permission("site:create")),
    db: Session = Depends(get_db)
):
    service = SiteService(db)
    return service.create_site(data.model_dump())


@site_router.get("/{site_id}", response_model=SiteResponse, tags=["Site Management"])
async def get_site(
    site_id: str,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = SiteService(db)
    site = service.get_site(site_id)
    if not site:
        raise HTTPException(status_code=404, detail="Site not found")
    return site


@site_router.put("/{site_id}", response_model=SiteResponse, tags=["Site Management"])
async def update_site(
    site_id: str,
    data: SiteCreate,
    current_user: Dict = Depends(require_permission("site:edit")),
    db: Session = Depends(get_db)
):
    service = SiteService(db)
    result = service.update_site(site_id, data.model_dump())
    if not result:
        raise HTTPException(status_code=404, detail="Site not found")
    return result


@site_router.delete("/{site_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Site Management"])
async def delete_site(
    site_id: str,
    current_user: Dict = Depends(require_permission("site:delete")),
    db: Session = Depends(get_db)
):
    service = SiteService(db)
    if not service.delete_site(site_id):
        raise HTTPException(status_code=404, detail="Site not found")


# =============================================
# DEPARTMENT MANAGEMENT
# =============================================

dept_router = APIRouter(prefix="/departments", tags=["Department Management"])


@dept_router.get("", response_model=List[DepartmentResponse], tags=["Department Management"])
async def list_departments(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = DepartmentService(db)
    return service.list_departments(site_id=site_id)


@dept_router.post("", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED, tags=["Department Management"])
async def create_department(
    data: DepartmentCreate,
    current_user: Dict = Depends(require_permission("department:create")),
    db: Session = Depends(get_db)
):
    service = DepartmentService(db)
    return service.create_department(data.model_dump())


@dept_router.put("/{dept_id}", response_model=DepartmentResponse, tags=["Department Management"])
async def update_department(
    dept_id: str,
    data: DepartmentCreate,
    current_user: Dict = Depends(require_permission("department:edit")),
    db: Session = Depends(get_db)
):
    service = DepartmentService(db)
    result = service.update_department(dept_id, data.model_dump())
    if not result:
        raise HTTPException(status_code=404, detail="Department not found")
    return result


# =============================================
# EMPLOYEE MANAGEMENT
# =============================================

emp_router = APIRouter(prefix="/employees", tags=["Employee Management"])


@emp_router.get("", response_model=List[EmployeeResponse], tags=["Employee Management"])
async def list_employees(
    site_id: Optional[str] = Query(None),
    dept_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = EmployeeService(db)
    return service.list_employees(site_id=site_id, dept_id=dept_id)


@emp_router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED, tags=["Employee Management"])
async def create_employee(
    data: EmployeeCreate,
    current_user: Dict = Depends(require_permission("employee:create")),
    db: Session = Depends(get_db)
):
    service = EmployeeService(db)
    return service.create_employee(data.model_dump())


@emp_router.put("/{employee_id}", response_model=EmployeeResponse, tags=["Employee Management"])
async def update_employee(
    employee_id: str,
    data: EmployeeCreate,
    current_user: Dict = Depends(require_permission("employee:edit")),
    db: Session = Depends(get_db)
):
    service = EmployeeService(db)
    result = service.update_employee(employee_id, data.model_dump())
    if not result:
        raise HTTPException(status_code=404, detail="Employee not found")
    return result


# =============================================
# CONTRACTOR MANAGEMENT
# =============================================

ctr_router = APIRouter(prefix="/contractors", tags=["Contractor Management"])


@ctr_router.get("", response_model=List[ContractorResponse], tags=["Contractor Management"])
async def list_contractors(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = ContractorService(db)
    return service.list_contractors(site_id=site_id)


@ctr_router.post("", response_model=ContractorResponse, status_code=status.HTTP_201_CREATED, tags=["Contractor Management"])
async def create_contractor(
    data: ContractorCreate,
    current_user: Dict = Depends(require_permission("contractor:create")),
    db: Session = Depends(get_db)
):
    service = ContractorService(db)
    return service.create_contractor(data.model_dump())


# =============================================
# EQUIPMENT MANAGEMENT
# =============================================

eq_router = APIRouter(prefix="/equipment", tags=["Equipment Management"])


@eq_router.get("", response_model=List[EquipmentResponse], tags=["Equipment Management"])
async def list_equipment(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = EquipmentService(db)
    return service.list_equipment(site_id=site_id)


@eq_router.post("", response_model=EquipmentResponse, status_code=status.HTTP_201_CREATED, tags=["Equipment Management"])
async def create_equipment(
    data: EquipmentCreate,
    current_user: Dict = Depends(require_permission("equipment:create")),
    db: Session = Depends(get_db)
):
    service = EquipmentService(db)
    return service.create_equipment(data.model_dump())


@eq_router.get("/overdue", response_model=List[EquipmentResponse], tags=["Equipment Management"])
async def get_overdue_equipment(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = EquipmentService(db)
    return service.get_overdue_equipment(site_id=site_id)


# =============================================
# INCIDENT MANAGEMENT
# =============================================

inc_router = APIRouter(prefix="/incidents", tags=["Incident Management"])


@inc_router.get("", response_model=List[IncidentResponse], tags=["Incident Management"])
async def list_incidents(
    site_id: Optional[str] = Query(None),
    severity: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = IncidentService(db)
    return service.list_incidents(
        site_id=site_id, severity=severity, status=status,
        page=page, page_size=page_size
    )


@inc_router.post("", response_model=IncidentResponse, status_code=status.HTTP_201_CREATED, tags=["Incident Management"])
async def create_incident(
    data: IncidentCreate,
    current_user: Dict = Depends(require_permission("incident:create")),
    db: Session = Depends(get_db)
):
    service = IncidentService(db)
    return service.create_incident(data.model_dump())


@inc_router.get("/{incident_id}", response_model=IncidentResponse, tags=["Incident Management"])
async def get_incident(
    incident_id: str,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = IncidentService(db)
    inc = service.get_incident(incident_id)
    if not inc:
        raise HTTPException(status_code=404, detail="Incident not found")
    return inc


@inc_router.put("/{incident_id}", response_model=IncidentResponse, tags=["Incident Management"])
async def update_incident(
    incident_id: str,
    data: IncidentUpdate,
    current_user: Dict = Depends(require_permission("incident:edit")),
    db: Session = Depends(get_db)
):
    service = IncidentService(db)
    result = service.update_incident(incident_id, data.model_dump(exclude_unset=True))
    if not result:
        raise HTTPException(status_code=404, detail="Incident not found")
    return result


@inc_router.get("/stats", tags=["Incident Management"])
async def get_incident_stats(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = ExecutiveDashboardService(db)
    return service.get_incident_stats(site_id=site_id)


# =============================================
# PTW MANAGEMENT
# =============================================

ptw_router = APIRouter(prefix="/ptw", tags=["PTW Management"])


@ptw_router.get("", response_model=List[PTWResponse], tags=["PTW Management"])
async def list_ptws(
    site_id: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = PTWService(db)
    return service.list_ptws(
        site_id=site_id, status=status, page=page, page_size=page_size
    )


@ptw_router.post("", response_model=PTWResponse, status_code=status.HTTP_201_CREATED, tags=["PTW Management"])
async def create_ptw(
    data: PTWCreate,
    current_user: Dict = Depends(require_permission("ptw:create")),
    db: Session = Depends(get_db)
):
    service = PTWService(db)
    return service.create_ptw(data.model_dump())


@ptw_router.put("/{ptw_id}", response_model=PTWResponse, tags=["PTW Management"])
async def update_ptw(
    ptw_id: str,
    data: PTWUpdate,
    current_user: Dict = Depends(require_permission("ptw:edit")),
    db: Session = Depends(get_db)
):
    service = PTWService(db)
    result = service.update_ptw(ptw_id, data.model_dump(exclude_unset=True))
    if not result:
        raise HTTPException(status_code=404, detail="PTW not found")
    return result


# =============================================
# TRAINING MANAGEMENT
# =============================================

trn_router = APIRouter(prefix="/training", tags=["Training Management"])


@trn_router.get("", response_model=List[TrainingResponse], tags=["Training Management"])
async def list_trainings(
    site_id: Optional[str] = Query(None),
    employee_id: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = TrainingService(db)
    return service.list_trainings(
        site_id=site_id, employee_id=employee_id, page=page, page_size=page_size
    )


@trn_router.post("", response_model=TrainingResponse, status_code=status.HTTP_201_CREATED, tags=["Training Management"])
async def create_training(
    data: TrainingCreate,
    current_user: Dict = Depends(require_permission("training:create")),
    db: Session = Depends(get_db)
):
    service = TrainingService(db)
    return service.create_training(data.model_dump())


@trn_router.put("/{training_id}", response_model=TrainingResponse, tags=["Training Management"])
async def update_training(
    training_id: str,
    data: TrainingUpdate,
    current_user: Dict = Depends(require_permission("training:edit")),
    db: Session = Depends(get_db)
):
    service = TrainingService(db)
    result = service.update_training(training_id, data.model_dump(exclude_unset=True))
    if not result:
        raise HTTPException(status_code=404, detail="Training not found")
    return result


# =============================================
# INSPECTION MANAGEMENT
# =============================================

insp_router = APIRouter(prefix="/inspections", tags=["Inspection Management"])


@insp_router.get("", response_model=List[InspectionResponse], tags=["Inspection Management"])
async def list_inspections(
    site_id: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = InspectionService(db)
    return service.list_inspections(site_id=site_id, page=page, page_size=page_size)


@insp_router.post("", response_model=InspectionResponse, status_code=status.HTTP_201_CREATED, tags=["Inspection Management"])
async def create_inspection(
    data: InspectionCreate,
    current_user: Dict = Depends(require_permission("equipment:inspect")),
    db: Session = Depends(get_db)
):
    service = InspectionService(db)
    return service.create_inspection(data.model_dump())


# =============================================
# OBSERVATION MANAGEMENT
# =============================================

obs_router = APIRouter(prefix="/observations", tags=["Observation Management"])


@obs_router.get("", response_model=List[ObservationResponse], tags=["Observation Management"])
async def list_observations(
    site_id: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = ObservationService(db)
    return service.list_observations(site_id=site_id, page=page, page_size=page_size)


@obs_router.post("", response_model=ObservationResponse, status_code=status.HTTP_201_CREATED, tags=["Observation Management"])
async def create_observation(
    data: ObservationCreate,
    current_user: Dict = Depends(require_permission("incident:create")),
    db: Session = Depends(get_db)
):
    service = ObservationService(db)
    return service.create_observation(data.model_dump())


# =============================================
# ENVIRONMENTAL MANAGEMENT
# =============================================

env_router = APIRouter(prefix="/environmental", tags=["Environmental Management"])


@env_router.get("", response_model=List[EnvironmentalResponse], tags=["Environmental Management"])
async def list_environmental(
    site_id: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = EnvironmentalService(db)
    return service.list_environmental(site_id=site_id, page=page, page_size=page_size)


@env_router.post("", response_model=EnvironmentalResponse, status_code=status.HTTP_201_CREATED, tags=["Environmental Management"])
async def create_environmental(
    data: EnvironmentalCreate,
    current_user: Dict = Depends(require_permission("environmental:input")),
    db: Session = Depends(get_db)
):
    service = EnvironmentalService(db)
    return service.create_environmental(data.model_dump())


# =============================================
# EXECUTIVE DASHBOARD
# =============================================

dash_router = APIRouter(prefix="/dashboard", tags=["Executive Dashboard"])


@dash_router.get("/kpi", response_model=List[KPICard], tags=["Executive Dashboard"])
async def get_kpi_cards(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = ExecutiveDashboardService(db)
    return service.get_kpi_cards(site_id=site_id)


@dash_router.get("/stats", tags=["Executive Dashboard"])
async def get_dashboard_stats(
    site_id: Optional[str] = Query(None),
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = ExecutiveDashboardService(db)
    return {
        "incidents": service.get_incident_stats(site_id=site_id),
        "ptw": service.get_ptw_stats(site_id=site_id),
        "training": service.get_training_stats(),
        "environmental": service.get_environmental_stats(site_id=site_id),
        "generated_at": datetime.utcnow(),
    }


# Register all sub-routers
router.include_router(site_router)
router.include_router(dept_router)
router.include_router(emp_router)
router.include_router(ctr_router)
router.include_router(eq_router)
router.include_router(inc_router)
router.include_router(ptw_router)
router.include_router(trn_router)
router.include_router(insp_router)
router.include_router(obs_router)
router.include_router(env_router)
router.include_router(dash_router)


# =============================================
# SHAREPOINT FORMS WEBHOOK
# =============================================

sp_router = APIRouter(prefix="/sharepoint", tags=["SharePoint Forms"])


@sp_router.post("/incident", tags=["SharePoint Forms"])
async def sharepoint_incident_webhook(
    data: Dict,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Receive incident form submission from SharePoint/Microsoft Forms."""
    service = IncidentService(db)
    incident_data = {
        "incident_id": data.get("IncidentID", f"INC-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"),
        "incident_type": data.get("IncidentType", "Near Miss"),
        "incident_category": data.get("Category", "Unsafe Act"),
        "severity_class": data.get("Severity", "Minor"),
        "incident_location": data.get("Location", ""),
        "incident_date": data.get("Date", datetime.utcnow().isoformat()),
        "site_id": data.get("SiteID", "all"),
        "case_status": "Reported",
        "root_cause": data.get("RootCause", ""),
        "corrective_action": data.get("CorrectiveAction", ""),
    }
    return service.create_incident(incident_data)


@sp_router.post("/observation", tags=["SharePoint Forms"])
async def sharepoint_observation_webhook(
    data: Dict,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Receive safety observation from SharePoint/Microsoft Forms."""
    service = ObservationService(db)
    obs_data = {
        "observation_id": data.get("ObservationID", f"OBS-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"),
        "site_id": data.get("SiteID", "all"),
        "observation_date": data.get("Date", date.today().isoformat()),
        "type": data.get("Type", "Unsafe Condition"),
        "description": data.get("Description", ""),
        "reporter": data.get("Reporter", ""),
        "status": "Open",
    }
    return service.create_observation(obs_data)


@sp_router.post("/ptw", tags=["SharePoint Forms"])
async def sharepoint_ptw_webhook(
    data: Dict,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Receive PTW request from SharePoint/Microsoft Forms."""
    service = PTWService(db)
    ptw_data = {
        "ptw_id": data.get("PTWID", f"PTW-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"),
        "ptw_type": data.get("Type", "Routine"),
        "ptw_category": data.get("Category", "Routine"),
        "site_id": data.get("SiteID", "all"),
        "workstation": data.get("Workstation", ""),
        "start_at": data.get("StartDateTime", datetime.utcnow().isoformat()),
        "end_at": data.get("EndDateTime", None),
        "ptw_status": "OPEN",
        "issued_by": data.get("IssuedBy", ""),
    }
    return service.create_ptw(ptw_data)


router.include_router(sp_router)
