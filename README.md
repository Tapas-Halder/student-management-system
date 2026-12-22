# Student Management System

A Student Management System built with **Python, FastAPI, and PostgreSQL**. This project provides RESTful APIs to manage student records with database integration, data validation, and a simple web-based frontend.

## 🚀 Live Demo

https://student-management-system-2cjb.onrender.com

## ✨ Features

- Create new student records.
- Retrieve all students.
- Retrieve individual student details.
- Update existing student information.
- Partially update student records.
- Delete student records.
- PostgreSQL database integration.
- SQLAlchemy ORM for database operations.
- Pydantic validation for request data.
- Interactive web-based frontend.
- Automatic API documentation with Swagger UI.
- Input validation and error handling.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |
| Render | Deployment |

## 📁 Project Structure

```text
Student-Management-System/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── index.html
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Student-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure PostgreSQL

Create a PostgreSQL database and configure your database connection using environment variables.

Do not upload database passwords or secret credentials to GitHub.

### 7. Run the application

```bash
uvicorn main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

**ReDoc:**

```text
http://127.0.0.1:8000/redoc
```

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building RESTful APIs using FastAPI.
- Integrating PostgreSQL with Python.
- Working with SQLAlchemy ORM.
- Implementing CRUD operations.
- Validating API request data using Pydantic.
- Structuring a backend application into multiple modules.
- Connecting a frontend with backend APIs.
- Deploying a Python application.

## 🔮 Future Improvements

- Authentication and authorization.
- Role-based access control.
- Pagination and advanced filtering.
- Improved automated testing.
- Better frontend user experience.

## 👨‍💻 Developer

**Tapas Halder**

BCA | Backend Development | Python | FastAPI | PostgreSQL | AI/ML

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.