# Automated Appointment Reminder System

## Overview

This project is a full-stack automation platform built with:

- **Backend:** FastAPI
- **Database:** PostgreSQL (or compatible SQL DB)
- **Scheduler:** APScheduler

The system allows administrators to create appointments and automatically schedule reminder notifications at exact times.

Example:  
If an appointment is at **2:30 PM**, a 1-hour reminder runs exactly at **1:30 PM**.

Unlike traditional polling systems, this platform schedules reminders as one-time jobs, ensuring efficiency and precision.

---

## Features

### Patient Management

- Create new patients
- Edit patient details
- Delete patients
- View patient list

### Appointment Management

- Create appointments
- Edit appointments
- Delete appointments
- Link appointments to patients

### Automated Reminders

- 24-hour reminders
- 1-hour reminders
- Custom reminder (minutes before)
- Exact-time execution (no per-minute checks)

### Settings

- Working hours configuration
- Default reminder rules
- Allowed recipient types
- System-wide automation preferences

---

## Architecture

### Frontend (Vue 3)

- Component-based structure
- Card-style UI
- Clean flexbox layout
- API-driven state management

### Backend (FastAPI)

- RESTful endpoints
- SQLAlchemy ORM
- Clear service layer
- Separated scheduling logic

### Scheduler (APScheduler)

- Uses `date` trigger for one-time jobs
- Jobs created at appointment creation
- Jobs reloaded on server restart
- Idempotent reminder functions
