from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from app.database import get_db
from app.schemas.appointment import AppointmentCreate, AppointmentRead

from app.crud.appointment import (
    create_appointment,
    get_appointment,
    list_appointments,
    delete_appointment,
    send_appointment_notification,
    schedule_appointment_reminders,
    cancel_appointment_reminders,
    get_appointments_today,
    get_appointments_tomorrow,
    get_available_slots

)
from app.database import get_db
from typing import List

router = APIRouter()

@router.get("/available")
def available_appointments(selected_date: date, db: Session = Depends(get_db)):
    slots = get_available_slots(db, selected_date)
    return {"date": selected_date, "available_slots": slots}


@router.post("/", response_model=AppointmentRead)
def create_appointment_endpoint(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    return create_appointment(db, appointment)

@router.get("/today", response_model=List[AppointmentRead])
def get_today_appointments_endpoint(db: Session = Depends(get_db)):
    return get_appointments_today(db)

@router.get("/tomorrow", response_model=List[AppointmentRead])
def get_tomorrow_appointments_endpoint(db: Session = Depends(get_db)):
    return get_appointments_tomorrow(db)

@router.get("/", response_model=List[AppointmentRead])
def list_appointments_endpoint(db: Session = Depends(get_db)):
    return list_appointments(db)


@router.get("/{appointment_id}", response_model=AppointmentRead)
def get_appointment_endpoint(appointment_id: int, db: Session = Depends(get_db)):
    return get_appointment(db, appointment_id)


@router.delete("/{appointment_id}", response_model=dict)
def delete_appointment_endpoint(appointment_id: int, db: Session = Depends(get_db)):
    return delete_appointment(db, appointment_id)


@router.post("/{id}/send-now", response_model=dict)
def send_now(id: int, db: Session = Depends(get_db)):
    return send_appointment_notification(db, id)


@router.post("/{id}/schedule-reminders", response_model=dict)
def schedule_reminders(id: int, db: Session = Depends(get_db)):
    return schedule_appointment_reminders(db, id)


@router.delete("/{id}/schedule-reminders", response_model=dict)
def cancel_reminders(id: int, db: Session = Depends(get_db)):
    return cancel_appointment_reminders(db, id)

