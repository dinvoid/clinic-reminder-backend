from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException
from app.models.patient import Patient
from app.schemas.patient import PatientCreate


def create_patient(db: Session, patient: PatientCreate):
    existing = db.query(Patient).filter(Patient.email == patient.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    new_patient = Patient(full_name=patient.full_name, email=patient.email)
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient

def delete_patient(db: Session, patient_id: int):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    db.delete(patient)
    db.commit()
    return {"detail": "Patient deleted successfully"}

def get_all_patients(db: Session):
    return db.query(Patient).all()

from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException

def get_all_patients(db: Session):
    return db.query(Patient).all()

def get_patient_by_email_or_name(db: Session, email: str = None, name: str = None):
    query = db.query(Patient)

    filters = []
    if email:
        filters.append(Patient.email.ilike(f"%{email}%"))
    if name:
        filters.append(Patient.full_name.ilike(f"%{name}%"))

    if filters:
        query = query.filter(or_(*filters))

    patients = query.all()
    if not patients:
        raise HTTPException(status_code=404, detail="No patients found")

    return patients