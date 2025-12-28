from pydantic import BaseModel, EmailStr

class PatientCreate(BaseModel):
    full_name: str
    email: EmailStr

class PatientRead(BaseModel):
    id: int
    full_name: str
    email: EmailStr

    class Config:
        from_attributes = True
