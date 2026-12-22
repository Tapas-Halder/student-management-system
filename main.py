from fastapi import FastAPI, HTTPException , Query
from pydantic import BaseModel, EmailStr, Field, ConfigDict, model_validator
from fastapi.responses import HTMLResponse
from pathlib import Path

students = [
    {
        "id": 1,
        "name": "Ram",
        "age": 21,
        "email": "ram@gmail.com",
        "course": "BCA"
    },
    {
        "id": 2,
        "name": "Sita",
        "age": 20,
        "email": "sita@gmail.com",
        "course": "BBA"
    },
    {
        "id": 3,
        "name": "Rahul",
        "age": 22,
        "email": "rahul@gmail.com",
        "course": "BCA"
    },
    {
        "id": 4,
        "name": "Priya",
        "age": 19,
        "email": "priya@gmail.com",
        "course": "BSc"
    },
    {
        "id": 5,
        "name": "Ayan",
        "age": 21,
        "email": "ayan@gmail.com",
        "course": "BTech"
    },
    {
        "id": 6,
        "name": "Sneha",
        "age": 20,
        "email": "sneha@gmail.com",
        "course": "BCA"
    },
    {
        "id": 7,
        "name": "Arjun",
        "age": 23,
        "email": "arjun@gmail.com",
        "course": "MCA"
    },
    {
        "id": 8,
        "name": "Riya",
        "age": 19,
        "email": "riya@gmail.com",
        "course": "BBA"
    },
    {
        "id": 9,
        "name": "Karan",
        "age": 22,
        "email": "karan@gmail.com",
        "course": "BCom"
    },
    {
        "id": 10,
        "name": "Ananya",
        "age": 20,
        "email": "ananya@gmail.com",
        "course": "BCA"
    },
    {
        "id": 11,
        "name": "Rohit",
        "age": 21,
        "email": "rohit@gmail.com",
        "course": "BTech"
    },
    {
        "id": 12,
        "name": "Pooja",
        "age": 22,
        "email": "pooja@gmail.com",
        "course": "BSc"
    },
    {
        "id": 13,
        "name": "Sourav",
        "age": 20,
        "email": "sourav@gmail.com",
        "course": "BCA"
    },
    {
        "id": 14,
        "name": "Neha",
        "age": 21,
        "email": "neha@gmail.com",
        "course": "BA"
    },
    {
        "id": 15,
        "name": "Aditya",
        "age": 23,
        "email": "aditya@gmail.com",
        "course": "MCA"
    },
    {
        "id": 16,
        "name": "Kavita",
        "age": 19,
        "email": "kavita@gmail.com",
        "course": "BBA"
    },
    {
        "id": 17,
        "name": "Suman",
        "age": 22,
        "email": "suman@gmail.com",
        "course": "BCom"
    },
    {
        "id": 18,
        "name": "Priyanshu",
        "age": 20,
        "email": "priyanshu@gmail.com",
        "course": "BCA"
    },
    {
        "id": 19,
        "name": "Ishita",
        "age": 21,
        "email": "ishita@gmail.com",
        "course": "BSc"
    },
    {
        "id": 20,
        "name": "Abhishek",
        "age": 22,
        "email": "abhishek@gmail.com",
        "course": "BTech"
    }
]

next_student_id = max(
    (student["id"] for student in students),
    default=0
) + 1


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=1, le=100)
    email: EmailStr
    course: str = Field(min_length=2, max_length=50)

class StudentUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=1, le=100)
    email: EmailStr
    course: str = Field(min_length=2, max_length=50)

class StudentPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=2, max_length=50)
    age: int | None = Field(default=None, ge=1, le=100)
    email: EmailStr | None = None
    course: str | None = Field(default=None, min_length=2, max_length=50)

    @model_validator(mode="after")
    def reject_null_values(self):
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")
        return self

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    course: str

class APIResponse(BaseModel):
    message: str
    student: StudentResponse


class StudentCountResponse(BaseModel):
    total_students: int

def find_student_by_id(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")

def check_duplicate_email(email: str, exclude_id: int | None = None):
    
    for student in students:
        if student["email"] == email and student["id"] != exclude_id :
            raise HTTPException(status_code=409, detail="Email already exists")

app = FastAPI(
    title="Student Management System",
    description="A Student CRUD REST API",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent

@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "index.html").read_text(encoding="utf-8")

@app.get("/about")
def about():
    return {
    "project": "Student Management System",
    "developer": "Tapas Halder",
    "version": "1.0"
   }

@app.post("/students", status_code=201 , response_model=APIResponse)
def create_student(student: StudentCreate):

    check_duplicate_email(student.email)

    global next_student_id
    
    new_student = {
        "id": next_student_id,
        "name": student.name,
        "age": student.age,
        "email": student.email,
        "course": student.course
    }

    students.append(new_student)
    next_student_id += 1

    return {
        "message": "Student created successfully",
        "student": new_student
    }

@app.get("/students" , response_model=list[StudentResponse])
def get_students(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)

):
    return students[skip: skip + limit]

@app.get("/students/count" , response_model=StudentCountResponse)
def count_students():
    return {"total_students": len(students)}

@app.get("/students/search" , response_model=list[StudentResponse])
def search_students(name: str = Query(min_length=2)):

    results = []

    for student in students:
        if name.lower() in student["name"].lower():
            results.append(student)
        
    return results


@app.get("/students/{student_id}" , response_model=StudentResponse)
def get_student(student_id: int):
    return find_student_by_id(student_id)


@app.put("/students/{student_id}" , response_model=APIResponse)
def update_student(student_id: int, student: StudentUpdate):

    existing_student = find_student_by_id(student_id)

    check_duplicate_email(student.email, exclude_id=student_id)

    existing_student["name"] = student.name
    existing_student["age"] = student.age
    existing_student["email"] = student.email
    existing_student["course"] = student.course

    return {
            "message": "Student updated successfully",
            "student": existing_student
    }

@app.patch("/students/{student_id}" , response_model=APIResponse)
def patch_student(student_id: int, student: StudentPatch):

    existing_student = find_student_by_id(student_id)
    
    update_data = student.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(status_code=400,detail="No fields provided for update")

    if "email" in update_data:
        check_duplicate_email(update_data["email"], exclude_id=student_id)

    existing_student.update(update_data)

    return {
        "message": "Student updated successfully",
        "student": existing_student
    }



@app.delete("/students/{student_id}" , response_model=APIResponse)
def delete_student(student_id: int):
        
    student = find_student_by_id(student_id)
    students.remove(student)
    return {
        "message": "Student deleted successfully",
        "student": student
    }
    


