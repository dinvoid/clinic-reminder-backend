from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
from app.database import SessionLocal
from app.models import Appointment, Patient

def send_reminder(appointment):
    print(f"Reminder for patient_id={appointment.patient_id} at {appointment.appointment_datetime }")

def schedule_jobs():
    session = SessionLocal()
    now = datetime.now()
    appointments = session.query(Appointment).all()
    
    scheduler = BackgroundScheduler()
    for appt in appointments:
        # Example: 1 day before
        run_time = appt.appointment_datetime  - timedelta(days=1)
        if run_time > now:
            scheduler.add_job(send_reminder, 'date', run_date=run_time, args=[appt])
    scheduler.start()
