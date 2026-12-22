
from fastapi import FastAPI, HTTPException, Query, Depends
from fastapi.responses import HTMLResponse
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import engine, Base, get_db
from models import Student

from schemas import (
    StudentCreate,
    StudentUpdate,
    StudentPatch,
    StudentResponse,
    APIResponse,
    StudentCountResponse
)


app = FastAPI(
    title="Student Management System",
    description="A Student CRUD REST API",
    version="2.0.0"
)

Base.metadata.create_all(bind=engine)

BASE_DIR = Path(__file__).resolve().parent


@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/about")
def about():
    return {
        "project": "Student Management System",
        "developer": "Tapas Halder",
        "version": "2.0"
    }


# CREATE STUDENT
@app.post("/students", status_code=201, response_model=APIResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    new_student = Student(
        name=student.name,
        age=student.age,
        email=str(student.email),
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student created successfully",
        "student": new_student
    }


# GET ALL STUDENTS
@app.get("/students", response_model=list[StudentResponse])
def get_students(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    students = db.query(Student).offset(skip).limit(limit).all()

    return students


# COUNT STUDENTS
@app.get("/students/count", response_model=StudentCountResponse)
def count_students(db: Session = Depends(get_db)):

    total = db.query(func.count(Student.id)).scalar()

    return {"total_students": total}


# SEARCH STUDENTS
@app.get("/students/search", response_model=list[StudentResponse])
def search_students(
    name: str = Query(min_length=2),
    db: Session = Depends(get_db)
):
    students = db.query(Student).filter(
        Student.name.ilike(f"%{name}%")
    ).all()

    return students


# GET STUDENT BY ID
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# UPDATE STUDENT
@app.put("/students/{student_id}", response_model=APIResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if existing_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    duplicate = db.query(Student).filter(
        Student.email == student.email,
        Student.id != student_id
    ).first()

    if duplicate:
        raise HTTPException(status_code=409, detail="Email already exists")

    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.email = str(student.email)
    existing_student.course = student.course

    db.commit()
    db.refresh(existing_student)

    return {
        "message": "Student updated successfully",
        "student": existing_student
    }


# PATCH STUDENT
@app.patch("/students/{student_id}", response_model=APIResponse)
def patch_student(
    student_id: int,
    student: StudentPatch,
    db: Session = Depends(get_db)
):
    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if existing_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    update_data = student.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    if "email" in update_data:
        duplicate = db.query(Student).filter(
            Student.email == update_data["email"],
            Student.id != student_id
        ).first()

        if duplicate:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

        update_data["email"] = str(update_data["email"])

    for key, value in update_data.items():
        setattr(existing_student, key, value)

    db.commit()
    db.refresh(existing_student)

    return {
        "message": "Student updated successfully",
        "student": existing_student
    }


# DELETE STUDENT
@app.delete("/students/{student_id}", response_model=APIResponse)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {
        "message": "Student deleted successfully",
        "student": student
    }
