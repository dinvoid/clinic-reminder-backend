
from datetime import datetime, timedelta, time
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.appointment import Appointment, AppointmentStatus
from app.schemas.appointment import AppointmentCreate
from app.scheduler import schedule_reminder_jobs  # import scheduler function

def get_available_slots(db: Session, date: datetime.date, slot_minutes: int = 30):
    """
    Returns available time slots for a given date between 8:00 AM and 5:00 PM
    """
    # Clinic working hours
    start_hour = 8   # 8 AM
    end_hour = 17    # 5 PM

    # Generate all slots for the day
    slots = []
    current_time = datetime.combine(date, time(hour=start_hour))
    end_time = datetime.combine(date, time(hour=end_hour))

    while current_time < end_time:
        slots.append(current_time)
        current_time += timedelta(minutes=slot_minutes)

    # Get booked appointments for the day
    booked_appts = db.query(Appointment).filter(
        Appointment.appointment_datetime >= datetime.combine(date, time.min),
        Appointment.appointment_datetime < datetime.combine(date, time.max),
        Appointment.status == AppointmentStatus.SCHEDULED
    ).all()

    # Remove booked slots
    booked_times = {appt.appointment_datetime for appt in booked_appts}
    available_slots = [slot for slot in slots if slot not in booked_times]

    # Return as strings for frontend like "08:00 AM"
    return [slot.strftime("%I:%M %p") for slot in available_slots]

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