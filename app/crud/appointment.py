from sqlalchemy.orm import Session
from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate
from fastapi import HTTPException
from datetime import datetime

def create_appointment(db: Session, appointment: AppointmentCreate):
    new_appointment = Appointment(
        patient_id=appointment.patient_id,
        appointment_datetime=appointment.appointment_datetime ,  # Updated field name
        notes=appointment.notes
    )
    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)
    return new_appointment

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