# create_tables.py
from app.database import Base, engine
from app.models.appointment import Appointment

# Drop only the appointments table
Appointment.__table__.drop(bind=engine)
print("Appointments table dropped successfully!")

# Create all tables based on the models
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")