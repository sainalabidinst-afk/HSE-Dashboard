"""
Lightweight Services for HSE Platform MVP.
Business logic orchestration for core operational modules.
"""

from typing import List, Dict, Any, Optional
from datetime import date, datetime, timedelta
from sqlalchemy.orm import Session

from app.repositories.lightweight import (
    SiteRepository, DepartmentRepository, EmployeeRepository,
    ContractorRepository, EquipmentRepository,
    IncidentRepository, PTWRepository, TrainingRepository,
    InspectionRepository, ObservationRepository, EnvironmentalRepository
)


class SiteService:
    def __init__(self, db: Session):
        self.repo = SiteRepository(db)

    def list_sites(self, **filters) -> Dict[str, Any]:
        return self.repo.get_all(**filters)

    def get_site(self, site_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.get_by_id(site_id)

    def create_site(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def update_site(self, site_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.repo.update(site_id, data)

    def delete_site(self, site_id: str) -> bool:
        return self.repo.delete(site_id)


class DepartmentService:
    def __init__(self, db: Session):
        self.repo = DepartmentRepository(db)

    def list_departments(self, site_id: Optional[str] = None, **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, **filters)

    def create_department(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def update_department(self, dept_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.repo.update(dept_id, data)


class EmployeeService:
    def __init__(self, db: Session):
        self.repo = EmployeeRepository(db)

    def list_employees(self, site_id: Optional[str] = None, dept_id: Optional[str] = None,
                       **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, dept_id=dept_id, **filters)

    def create_employee(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def update_employee(self, employee_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.repo.update(employee_id, data)


class ContractorService:
    def __init__(self, db: Session):
        self.repo = ContractorRepository(db)

    def list_contractors(self, site_id: Optional[str] = None, **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, **filters)

    def create_contractor(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)


class EquipmentService:
    def __init__(self, db: Session):
        self.repo = EquipmentRepository(db)

    def list_equipment(self, site_id: Optional[str] = None, **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, **filters)

    def create_equipment(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def get_overdue_equipment(self, site_id: Optional[str] = None) -> List[Dict[str, Any]]:
        result = self.repo.get_all(site_id=site_id, page=1, page_size=1000)
        items = result["items"]
        today = date.today()
        return [
            item for item in items
            if (item.get("next_inspection") and item["next_inspection"] < today)
            or (item.get("certification_expiry") and item["certification_expiry"] < today)
        ]


class IncidentService:
    def __init__(self, db: Session):
        self.repo = IncidentRepository(db)

    def list_incidents(self, site_id: Optional[str] = None,
                       severity: Optional[str] = None,
                       status: Optional[str] = None,
                       page: int = 1, page_size: int = 50,
                       **filters) -> Dict[str, Any]:
        return self.repo.get_all(
            site_id=site_id, severity_class=severity, case_status=status,
            page=page, page_size=page_size, **filters
        )

    def get_incident(self, incident_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.get_by_id(incident_id)

    def create_incident(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def update_incident(self, incident_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.repo.update(incident_id, data)

    def get_stats(self, site_id: Optional[str] = None) -> Dict[str, Any]:
        result = self.repo.get_all(site_id=site_id, page=1, page_size=10000)
        items = result["items"]
        by_severity: Dict[str, int] = {}
        by_category: Dict[str, int] = {}
        fatality_count = 0
        for item in items:
            sev = item.get("severity_class", "Unknown")
            cat = item.get("incident_category", "Unknown")
            by_severity[sev] = by_severity.get(sev, 0) + 1
            by_category[cat] = by_category.get(cat, 0) + 1
            if sev == "Fatal":
                fatality_count += 1
        return {
            "total": len(items),
            "by_severity": by_severity,
            "by_category": by_category,
            "fatality_count": fatality_count,
        }


class PTWService:
    def __init__(self, db: Session):
        self.repo = PTWRepository(db)

    def list_ptws(self, site_id: Optional[str] = None,
                  status: Optional[str] = None,
                  page: int = 1, page_size: int = 50,
                  **filters) -> Dict[str, Any]:
        return self.repo.get_all(
            site_id=site_id, ptw_status=status,
            page=page, page_size=page_size, **filters
        )

    def create_ptw(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def update_ptw(self, ptw_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.repo.update(ptw_id, data)

    def get_stats(self, site_id: Optional[str] = None) -> Dict[str, Any]:
        result = self.repo.get_all(site_id=site_id, page=1, page_size=10000)
        items = result["items"]
        open_count = sum(1 for i in items if i.get("ptw_status") == "OPEN")
        closed_count = sum(1 for i in items if i.get("ptw_status") == "CLOSED")
        violation_count = sum(i.get("violation_count", 0) or 0 for i in items)
        return {
            "total_open": open_count,
            "total_closed": closed_count,
            "violation_count": violation_count,
        }


class TrainingService:
    def __init__(self, db: Session):
        self.repo = TrainingRepository(db)

    def list_trainings(self, site_id: Optional[str] = None,
                       employee_id: Optional[str] = None,
                       page: int = 1, page_size: int = 50,
                       **filters) -> Dict[str, Any]:
        return self.repo.get_all(
            site_id=site_id, employee_id=employee_id,
            page=page, page_size=page_size, **filters
        )

    def create_training(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def update_training(self, training_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.repo.update(training_id, data)

    def get_stats(self) -> Dict[str, Any]:
        result = self.repo.get_all(page=1, page_size=10000)
        items = result["items"]
        total = len(items)
        expired = sum(1 for i in items
                      if i.get("expiry_date") and i["expiry_date"] < date.today()
                      and i.get("status") != "Expired")
        pending = sum(1 for i in items if i.get("status") == "Pending")
        compliance = round((1 - expired / max(total, 1)) * 100, 2) if total > 0 else 100.0
        return {
            "total": total,
            "expired": expired,
            "pending": pending,
            "compliance_percent": compliance,
        }


class InspectionService:
    def __init__(self, db: Session):
        self.repo = InspectionRepository(db)

    def list_inspections(self, site_id: Optional[str] = None,
                         page: int = 1, page_size: int = 50,
                         **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, page=page, page_size=page_size, **filters)

    def create_inspection(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)


class ObservationService:
    def __init__(self, db: Session):
        self.repo = ObservationRepository(db)

    def list_observations(self, site_id: Optional[str] = None,
                          page: int = 1, page_size: int = 50,
                          **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, page=page, page_size=page_size, **filters)

    def create_observation(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)


class EnvironmentalService:
    def __init__(self, db: Session):
        self.repo = EnvironmentalRepository(db)

    def list_environmental(self, site_id: Optional[str] = None,
                           page: int = 1, page_size: int = 50,
                           **filters) -> Dict[str, Any]:
        return self.repo.get_all(site_id=site_id, page=page, page_size=page_size, **filters)

    def create_environmental(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.repo.create(data)

    def get_stats(self, site_id: Optional[str] = None) -> Dict[str, Any]:
        result = self.repo.get_all(site_id=site_id, page=1, page_size=10000)
        items = result["items"]
        exceedances = sum(1 for i in items if i.get("exceeded"))
        by_parameter: Dict[str, int] = {}
        for item in items:
            param = item.get("parameter_name", "Unknown")
            by_parameter[param] = by_parameter.get(param, 0) + 1
        return {
            "total_readings": len(items),
            "exceedances": exceedances,
            "by_parameter": by_parameter,
        }


class ExecutiveDashboardService:
    def __init__(self, db: Session):
        self.db = db
        self.incident_repo = IncidentRepository(db)
        self.ptw_repo = PTWRepository(db)
        self.training_repo = TrainingRepository(db)
        self.observation_repo = ObservationRepository(db)
        self.environmental_repo = EnvironmentalRepository(db)

    def get_kpi_cards(self, site_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Return 8 core KPI cards for executive dashboard."""
        now = datetime.utcnow()
        period_days = 30

        # Incident stats
        inc_result = self.incident_repo.get_all(
            site_id=site_id, page=1, page_size=10000
        )
        incidents = inc_result["items"]
        lti_count = sum(1 for i in incidents if i.get("severity_class") == "Fatal")
        recordable = sum(1 for i in incidents
                         if i.get("severity_class") in ("LTI", "MTI", "Fatal"))
        man_hours = 100000  # placeholder
        ltifr = round((recordable * 1000000) / man_hours, 2) if man_hours > 0 else 0
        trir = round(((recordable) * 200000) / man_hours, 2) if man_hours > 0 else 0

        # PTW stats
        ptw_result = self.ptw_repo.get_all(site_id=site_id, page=1, page_size=10000)
        ptws = ptw_result["items"]
        ptw_open = sum(1 for p in ptws if p.get("ptw_status") == "OPEN")
        ptw_closed = sum(1 for p in ptws if p.get("ptw_status") == "CLOSED")
        ptw_compliance = round((ptw_closed / max(ptw_open + ptw_closed, 1)) * 100, 2)

        # Training stats
        train_result = self.training_repo.get_all(page=1, page_size=10000)
        trainings = train_result["items"]
        expired = sum(1 for t in trainings
                      if t.get("expiry_date") and t["expiry_date"] < date.today()
                      and t.get("status") != "Expired")
        training_compliance = round((1 - expired / max(len(trainings), 1)) * 100, 2)

        # Observation stats
        obs_result = self.observation_repo.get_all(site_id=site_id, page=1, page_size=10000)
        observations = obs_result["items"]
        near_miss_rate = round(len(observations) / 10, 2)  # placeholder

        # Environmental stats
        env_result = self.environmental_repo.get_all(site_id=site_id, page=1, page_size=10000)
        env_readings = env_result["items"]
        exceedances = sum(1 for e in env_readings if e.get("exceeded"))
        audit_compliance = round((1 - exceedances / max(len(env_readings), 1)) * 100, 2)

        return [
            {"label": "LTIFR", "value": ltifr, "unit": "/1M hours", "status": "green" if ltifr < 1 else "amber", "subtext": "Target: < 1.0"},
            {"label": "TRIR", "value": trir, "unit": "/200k hours", "status": "green" if trir < 2 else "amber", "subtext": "Target: < 2.0"},
            {"label": "Fatality", "value": lti_count, "unit": "count", "status": "green" if lti_count == 0 else "red", "subtext": "Target: 0"},
            {"label": "Near Miss Rate", "value": near_miss_rate, "unit": "/1k workers", "status": "green", "subtext": "Target: > 15"},
            {"label": "PTW Compliance", "value": ptw_compliance, "unit": "%", "status": "green" if ptw_compliance >= 98 else "amber", "subtext": "Target: > 98%"},
            {"label": "Training Compliance", "value": training_compliance, "unit": "%", "status": "green" if training_compliance >= 95 else "amber", "subtext": "Target: > 95%"},
            {"label": "Audit Compliance", "value": audit_compliance, "unit": "%", "status": "green" if audit_compliance >= 90 else "amber", "subtext": "Target: > 90%"},
            {"label": "Corrective Action Closure", "value": 100, "unit": "%", "status": "green", "subtext": "Target: 100%"},
        ]

    def get_incident_stats(self, site_id: Optional[str] = None) -> Dict[str, Any]:
        result = self.incident_repo.get_all(site_id=site_id, page=1, page_size=10000)
        items = result["items"]
        by_severity: Dict[str, int] = {}
        by_category: Dict[str, int] = {}
        fatality_count = 0
        for item in items:
            sev = item.get("severity_class", "Unknown")
            cat = item.get("incident_category", "Unknown")
            by_severity[sev] = by_severity.get(sev, 0) + 1
            by_category[cat] = by_category.get(cat, 0) + 1
            if sev == "Fatal":
                fatality_count += 1
        return {
            "total": len(items),
            "by_severity": by_severity,
            "by_category": by_category,
            "fatality_count": fatality_count,
        }

    def get_ptw_stats(self, site_id: Optional[str] = None) -> Dict[str, Any]:
        result = self.ptw_repo.get_all(site_id=site_id, page=1, page_size=10000)
        items = result["items"]
        open_count = sum(1 for i in items if i.get("ptw_status") == "OPEN")
        closed_count = sum(1 for i in items if i.get("ptw_status") == "CLOSED")
        violation_count = sum(i.get("violation_count", 0) or 0 for i in items)
        return {
            "total_open": open_count,
            "total_closed": closed_count,
            "violation_count": violation_count,
        }

    def get_training_stats(self) -> Dict[str, Any]:
        result = self.training_repo.get_all(page=1, page_size=10000)
        items = result["items"]
        total = len(items)
        expired = sum(1 for i in items
                      if i.get("expiry_date") and i["expiry_date"] < date.today()
                      and i.get("status") != "Expired")
        pending = sum(1 for i in items if i.get("status") == "Pending")
        compliance = round((1 - expired / max(total, 1)) * 100, 2) if total > 0 else 100.0
        return {
            "total": total,
            "expired": expired,
            "pending": pending,
            "compliance_percent": compliance,
        }

    def get_environmental_stats(self, site_id: Optional[str] = None) -> Dict[str, Any]:
        result = self.environmental_repo.get_all(site_id=site_id, page=1, page_size=10000)
        items = result["items"]
        exceedances = sum(1 for i in items if i.get("exceeded"))
        by_parameter: Dict[str, int] = {}
        for item in items:
            param = item.get("parameter_name", "Unknown")
            by_parameter[param] = by_parameter.get(param, 0) + 1
        return {
            "total_readings": len(items),
            "exceedances": exceedances,
            "by_parameter": by_parameter,
        }
