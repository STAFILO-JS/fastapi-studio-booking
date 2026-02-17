# Studio Booking API

A backend service for managing studio rooms and hourly bookings.  
Built with FastAPI and PostgreSQL, featuring booking overlap prevention and clean layered architecture.

---

## Overview

This project simulates a real-world booking system where users can reserve studio rooms by the hour. The API prevents double-booking by enforcing overlap validation at the service layer.

The project is structured to reflect production-style backend organization, separating routing, business logic, data models, and validation schemas.

---

## Features

- Create, list, update, and deactivate studio resources
- Create bookings with automatic overlap detection
- Prevent double-booking for the same time slot
- Cancel existing bookings
- Input validation with Pydantic
- Auto-generated Swagger documentation
- Database migrations using Alembic

---

## Tech Stack

- FastAPI  
- SQLAlchemy (2.0 style ORM)  
- PostgreSQL  
- Psycopg  
- Alembic (migrations)  
- Pydantic  
- Uvicorn  

---

## Architecture

The project follows a layered architecture:

App/  
├── API/        # Route layer (HTTP endpoints)  
├── Models/     # SQLAlchemy ORM models  
├── Schemas/    # Pydantic request/response models  
├── Services/   # Business logic (overlap validation, etc.)  
├── DB/         # Database engine & session setup  
alembic/        # Database migrations  

This separation ensures:

- Business logic is independent of the HTTP layer  
- Models are isolated from validation  
- The project is maintainable and scalable  

---

## Booking Overlap Logic

A booking is considered overlapping if:

existing.start_time < new_end_time  
AND  
existing.end_time > new_start_time  

If this condition is met for the same resource and the booking is active, the system returns a 409 Conflict.

---

## Setup Instructions

### 1. Clone the repository

git clone https://github.com/STAFILO-JS/fastapi-studio-booking.git  
cd fastapi-studio-booking  

### 2. Create virtual environment

python -m venv .venv  

Windows PowerShell:

.\.venv\Scripts\Activate.ps1  

### 3. Install dependencies

pip install -r requirements.txt  

### 4. Configure environment

Create a `.env` file based on `.env.example`:

DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/booking_db  

### 5. Run database migrations

alembic upgrade head  

### 6. Start the server

python -m uvicorn App.API.main:app --reload --port 9999  

Swagger documentation available at:

http://127.0.0.1:9999/docs  

---

## Example Requests

Create a resource:

POST /resources

{
  "name": "Room A",
  "price_per_hour": 50,
  "capacity": 3
}

Create a booking:

POST /bookings

{
  "resource_id": "RESOURCE_UUID",
  "customer_email": "user@example.com",
  "start_time": "2026-02-16T18:00:00+04:00",
  "end_time": "2026-02-16T20:00:00+04:00"
}

---

## Future Improvements

- Authentication & user accounts  
- Role-based access control  
- Payment integration  
- Docker support  
- Unit & integration tests  
- Cloud deployment  

---

## Author

Nika Zedginidze  
Backend Developer | FastAPI | PostgreSQL  
