# Student Management System

A Student Management System built using **FastAPI and Python**. This project provides REST API endpoints to manage student records with CRUD operations, data validation, searching, and pagination.

## Live Demo

https://student-management-system-2cjb.onrender.com

## API Documentation

https://student-management-system-2cjb.onrender.com/docs

## Features

- Create new student records
- Retrieve all students
- Retrieve a student by ID
- Update student information (PUT)
- Partially update student information (PATCH)
- Delete student records
- Search students by name
- Count total students
- Pagination using skip and limit
- Email validation using Pydantic
- Duplicate email prevention
- HTTP exception handling
- Request and response validation

## Technologies Used

- Python
- FastAPI
- Pydantic
- HTML
- CSS
- JavaScript
- Git & GitHub
- Render

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students` | Create a student |
| GET | `/students` | Get all students |
| GET | `/students/count` | Count students |
| GET | `/students/search?name=Ram` | Search students |
| GET | `/students/{id}` | Get student by ID |
| PUT | `/students/{id}` | Update student |
| PATCH | `/students/{id}` | Partially update student |
| DELETE | `/students/{id}` | Delete student |

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Tapas-Halder/student-management-system
```

### 2. Navigate to the project

```bash
cd Student-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn main:app --reload
```

Open http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

## Current Limitations

- Student records are currently stored in Python memory.
- Data is not permanently stored in a database.
- PostgreSQL database integration is planned for a future version.

## Developer

**Tapas Halder**

BCA Student | Python | FastAPI | Backend Development

GitHub: https://github.com/Tapas-Halder

---

This project was developed as part of my backend development learning journey.
