
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.appointment import Appointment, AppointmentStatus
from app.schemas.appointment import AppointmentCreate
from app.scheduler import schedule_reminder_jobs  # import scheduler function


# Create a new appointment
def create_appointment(db: Session, appointment: AppointmentCreate):
    # Check for existing non-cancelled appointment for the same patient
    existing = db.query(Appointment).filter(
        Appointment.patient_id == appointment.patient_id,
        Appointment.status != AppointmentStatus.CANCELLED
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Appointment already exists for this patient")

    # Create the new appointment
    new_appointment = Appointment(
        patient_id=appointment.patient_id,
        appointment_datetime=appointment.appointment_datetime,
        notes=appointment.notes,
        status=AppointmentStatus.SCHEDULED
    )

    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    # Schedule per-job reminders (24h and 1h)
    schedule_reminder_jobs(new_appointment)

    return new_appointment

def get_appointments_today(db: Session):
    now = datetime.now(timezone.utc)
    today_start = datetime(now.year, now.month, now.day, tzinfo=timezone.utc)
    today_end = today_start + timedelta(days=1)
    return db.query(Appointment).filter(
        Appointment.appointment_datetime >= today_start,
        Appointment.appointment_datetime < today_end
    ).all()

def get_appointments_tomorrow(db: Session):
    now = datetime.now(timezone.utc)
    tomorrow_start = datetime(now.year, now.month, now.day, tzinfo=timezone.utc) + timedelta(days=1)
    tomorrow_end = tomorrow_start + timedelta(days=1)
    return db.query(Appointment).filter(
        Appointment.appointment_datetime >= tomorrow_start,
        Appointment.appointment_datetime < tomorrow_end
    ).all()

def get_appointment(db: Session, appointment_id: int):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appointment

def list_appointments(db: Session):
    return db.query(Appointment).all()

def delete_appointment(db: Session, appointment_id: int):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    db.delete(appointment)
    db.commit()
    return {"detail": "Appointment deleted successfully"}

def send_appointment_notification(db: Session, appointment_id: int):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    # Logic to send notification (e.g., email or SMS)
    print(f"Notification sent for appointment ID {appointment_id}")
    return {"detail": "Notification sent successfully"}

def schedule_appointment_reminders(db: Session, appointment_id: int):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    # Logic to schedule reminders (e.g., using a task scheduler like Celery)
    print(f"Reminders scheduled for appointment ID {appointment_id}")
    return {"detail": "Reminders scheduled successfully"}

def cancel_appointment_reminders(db: Session, appointment_id: int):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    # Logic to cancel scheduled reminders
    print(f"Reminders canceled for appointment ID {appointment_id}")
    return {"detail": "Reminders canceled successfully"}