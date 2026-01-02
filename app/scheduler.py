# app/scheduler.py
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta, timezone
import smtplib
from email.mime.text import MIMEText
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.appointment import Appointment
from app.models.patient import Patient
from app.config import EMAIL_HOST, EMAIL_PORT, EMAIL_USER, EMAIL_PASS

def send_email(to_email: str, subject: str, body: str):
    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = EMAIL_USER
        msg["To"] = to_email

        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.sendmail(EMAIL_USER, to_email, msg.as_string())

        print(f"[INFO] Email sent to {to_email}")

    except Exception as e:
        print(f"[ERROR] Sending email to {to_email}: {e}")

def check_today_appointments():
    """Optimized: Only today's appointments, 1h reminders, 24h reminders only for tomorrow's appointments."""
    print("[INFO] check_today_appointments running every 1 minute.")
    session: Session = SessionLocal()
    now = datetime.now(timezone.utc)
    today_start = datetime(now.year, now.month, now.day, tzinfo=timezone.utc)
    today_end = today_start + timedelta(days=1)
    tomorrow_start = today_end
    tomorrow_end = tomorrow_start + timedelta(days=1)

    try:
        # 1. Appointments for today (for 1-hour reminders)
        today_appts = (
            session.query(Appointment)
            .join(Patient)
            .filter(
                Appointment.status == "SCHEDULED",
                Appointment.appointment_datetime >= today_start,
                Appointment.appointment_datetime < today_end,
                Appointment.reminder_1h_sent == False
            )
            .all()
        )

        # 2. Appointments for tomorrow (for 24-hour reminders)
        tomorrow_appts = (
            session.query(Appointment)
            .join(Patient)
            .filter(
                Appointment.status == "SCHEDULED",
                Appointment.appointment_datetime >= tomorrow_start,
                Appointment.appointment_datetime < tomorrow_end,
                Appointment.reminder_24h_sent == False
            )
            .all()
        )

        # Send 1-hour reminders
        for appt in today_appts:
            patient = appt.patient
            if not patient:
                continue
            reminder_time = appt.appointment_datetime - timedelta(hours=1)
            if now >= reminder_time:
                body = f"Hi {patient.full_name}, your appointment is in 1 hour at {appt.appointment_datetime.strftime('%I:%M %p')}."
                send_email(patient.email, "Appointment Reminder (1h)", body)
                appt.reminder_1h_sent = True

        # Send 24-hour reminders
        for appt in tomorrow_appts:
            patient = appt.patient
            if not patient:
                continue
            reminder_time = appt.appointment_datetime - timedelta(hours=24)
            if now >= reminder_time:
                body = f"Hi {patient.full_name}, your appointment is tomorrow at {appt.appointment_datetime.strftime('%b %d, %Y %I:%M %p')}."
                send_email(patient.email, "Appointment Reminder (24h)", body)
                appt.reminder_24h_sent = True

        session.commit()

    except Exception as e:
        print(f"[ERROR] Scheduler check failed: {e}")
    finally:
        session.close()
def schedule_reminder_jobs(appointment):
    # Example: just print for now
    print(f"Scheduling reminders for appointment ID {appointment.id}")

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(check_today_appointments, "interval", minutes=1)
    scheduler.start()
    print("[INFO] Scheduler started, optimized reminders running every 1 minute.")


