import os
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, time, timezone
from fastapi import FastAPI
from app.api import patients, appointments
from app.scheduler import start_scheduler
app = FastAPI(title="Clinic Reminder API")

app = FastAPI()

# Allow your frontend origin
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://localhost:8080"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Include routers
app.include_router(patients.router, prefix="/patients", tags=["Patients"])
app.include_router(appointments.router, prefix="/appointments", tags=["Appointments"])


if os.environ.get("RUN_MAIN") != "true":
   start_scheduler()

