from pydantic import BaseModel, EmailStr, Field, ConfigDict, model_validator


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=1, le=100)
    email: EmailStr
    course: str = Field(min_length=2, max_length=50)


class StudentUpdate(StudentCreate):
    pass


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

    model_config = ConfigDict(from_attributes=True)


class APIResponse(BaseModel):
    message: str
    student: StudentResponse


class StudentCountResponse(BaseModel):
    total_students: int
