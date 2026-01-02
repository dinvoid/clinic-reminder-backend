venv\Scripts\activate
uvicorn app.main:app --reload


Appointment Management System
Automated Scheduling & Email Reminders
An appointment management platform that simplifies scheduling and automatically notifies patients via email before their visit. By reducing no-shows and manual follow-ups, the system helps clinics operate more efficiently and deliver better patient care.
select * from appointments;

delete from appointments where id=3;

select * from patients;

commit;

update appointments set appointment_datetime='2025-12-28 15:24:26.115+08' where id=3;
update patients set email='dincanoybetalmos@gmail.com' where id=3;
update patients set email='ecbetalmos@gmail.com' where id=4;

UPDATE appointments 
SET appointment_datetime = '2025-12-28 14:10:00'  -- UTC time
WHERE id = 3;

-- Assume 1-hour reminder
UPDATE appointments
SET appointment_datetime = '2025-12-28 23:45:00+08'
WHERE id = 1;

select * from appointments;

select * from patients p left join appointments a on a.patient_id=p.id ;