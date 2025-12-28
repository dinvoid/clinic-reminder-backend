from fastapi import FastAPI
from app.api import patients, appointments

app = FastAPI(title="Clinic Reminder API")

# Include routers
app.include_router(patients.router, prefix="/patients", tags=["Patients"])
app.include_router(appointments.router, prefix="/appointments", tags=["Appointments"])
