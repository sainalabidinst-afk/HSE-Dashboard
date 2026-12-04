"""
Lightweight Repositories for HSE Platform MVP.
Generic CRUD pattern for core operational modules.
"""

from typing import List, Dict, Any, Optional
from datetime import date, datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc, func, and_, or_

from app.models.lightweight import (
    Site, Department, Employee, Contractor, Equipment,
    Incident, PTW, Training, Inspection, Observation, Environmental
)


class BaseLightweightRepository:
    """Generic base repository for lightweight tables."""

    def __init__(self, db: Session, model):
        self.db = db
        self.model = model
        self.id_field = self._get_id_field()

    def _get_id_field(self) -> str:
        pk = [c.name for c in self.model.__table__.primary_key.columns]
        return pk[0] if pk else "id"

    def get_by_id(self, record_id: str) -> Optional[Dict[str, Any]]:
        record = self.db.query(self.model).filter(
            getattr(self.model, self.id_field) == record_id
        ).first()
        if not record:
            return None
        return {c.name: getattr(record, c.name) for c in record.__table__.columns}

    def get_all(
        self,
        site_id: Optional[str] = None,
        page: int = 1,
        page_size: int = 50,
        sort_by: Optional[str] = None,
        sort_order: str = "desc",
        **filters
    ) -> Dict[str, Any]:
        query = self.db.query(self.model)

        if site_id and site_id != "all" and hasattr(self.model, "site_id"):
            query = query.filter(self.model.site_id == site_id)

        for key, value in filters.items():
            if value is not None and hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)

        total = query.count()

        sort_field = sort_by or "created_at"
        if hasattr(self.model, sort_field):
            if sort_order == "asc":
                query = query.order_by(asc(getattr(self.model, sort_field)))
            else:
                query = query.order_by(desc(getattr(self.model, sort_field)))

        offset = (page - 1) * page_size
        records = query.offset(offset).limit(page_size).all()

        items = [
            {c.name: getattr(r, c.name) for c in r.__table__.columns}
            for r in records
        ]

        return {
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": (total + page_size - 1) // page_size,
        }

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        record = self.model(**data)
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        return {c.name: getattr(record, c.name) for c in record.__table__.columns}

    def update(self, record_id: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        query = self.db.query(self.model).filter(
            getattr(self.model, self.id_field) == record_id
        )
        record = query.first()
        if not record:
            return None
        for key, value in data.items():
            if hasattr(record, key):
                setattr(record, key, value)
        self.db.commit()
        self.db.refresh(record)
        return {c.name: getattr(record, c.name) for c in record.__table__.columns}

    def delete(self, record_id: str) -> bool:
        query = self.db.query(self.model).filter(
            getattr(self.model, self.id_field) == record_id
        )
        record = query.first()
        if not record:
            return False
        self.db.delete(record)
        self.db.commit()
        return True


class SiteRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Site)


class DepartmentRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Department)


class EmployeeRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Employee)


class ContractorRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Contractor)


class EquipmentRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Equipment)


class IncidentRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Incident)


class PTWRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, PTW)


class TrainingRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Training)


class InspectionRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Inspection)


class ObservationRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Observation)


class EnvironmentalRepository(BaseLightweightRepository):
    def __init__(self, db: Session):
        super().__init__(db, Environmental)
