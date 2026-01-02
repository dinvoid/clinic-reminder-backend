from pydantic import BaseModel
from datetime import datetime

class AppointmentCreate(BaseModel):
    patient_id: int
    appointment_datetime : datetime
    notes: str = None

class AppointmentRead(BaseModel):
    id: int
    patient_id: int
    appointment_datetime : datetime
    notes: str = None

    class Config:
         from_attributes = True
         