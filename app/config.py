# app/config.py
from dotenv import load_dotenv
import os

load_dotenv()  # load variables from .env

DATABASE_URL = os.getenv("DATABASE_URL")
BREVO_API_KEY = os.getenv("BREVO_API_KEY")
