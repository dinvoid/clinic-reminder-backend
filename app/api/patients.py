from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.patient import PatientCreate, PatientRead
from app.crud.patient import (
    create_patient as crud_create_patient,
    delete_patient,
    get_all_patients,
    get_patient_by_email_or_name,
)
from app.database import get_db
from typing import List

router = APIRouter()


@router.post("/new", response_model=PatientRead)
def create_patient_endpoint(patient: PatientCreate, db: Session = Depends(get_db)):
    return crud_create_patient(db, patient)


@router.delete("/{patient_id}", response_model=dict)
def delete_patient_endpoint(patient_id: int, db: Session = Depends(get_db)):
    return delete_patient(db, patient_id)


@router.get("/all", response_model=List[PatientRead])
def get_all_patients_endpoint(db: Session = Depends(get_db)):
    return get_all_patients(db)


@router.get("/search", response_model=List[PatientRead])
def get_patient_by_email_or_name_endpoint(
    email: str = None, name: str = None, db: Session = Depends(get_db)
):
    return get_patient_by_email_or_name(db, email=email, name=name)
