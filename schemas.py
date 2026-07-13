from pydantic import BaseModel, Field


class ClassBase(BaseModel):
    subject_name: str = Field(..., min_length=1)
    class_code: str = Field(..., min_length=1)
    teacher_name: str = Field(..., min_length=1)
    student_count: int = Field(ge=0)


class ClassCreate(ClassBase):
    pass


class ClassUpdate(ClassBase):
    pass
