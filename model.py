from sqlalchemy import Column, Integer, String
from database import Base


class ClassModel(Base):
    __tablename__ = "class_sections"

    id = Column(Integer, primary_key=True, autoincrement=True)
    subject_name = Column(String(255), nullable=False)
    class_code = Column(String(255), nullable=False)
    teacher_name = Column(String(255), nullable=False)
    student_count = Column(Integer, nullable=False)
