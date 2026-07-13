from fastapi import FastAPI, Depends, Request, HTTPException
from database import Base, engine, get_db
from typing import Any
from sqlalchemy.orm import Session
from schemas import ClassCreate, ClassUpdate
import services as s


Base.metadata.create_all(bind=engine)
app = FastAPI()


def build_response(status_code: int, error: Any | None, message: str, data: Any):
    return {"statusCode": status_code, "error": error, "message": message, "data": data}


@app.get("/")
def test_connection():
    return {"message": "API đang chạy", "data": None}


@app.get("/class-sections")
def get_classes(request: Request, db: Session = Depends(get_db)):
    data = s.get_class_sections(db)

    return build_response(200, None, "Lấy danh sách lớp học thành công", data)


@app.get("/class-sections/search")
def get_classes_name(keyword: str, request: Request, db: Session = Depends(get_db)):
    data = s.get_class_by_name(keyword, db)
    return build_response(
        200, None, f"Lấy danh sách lớp học theo ({keyword}) thành công", data
    )


@app.post("/class-sections")
def create_class(request: Request, payload: ClassCreate, db: Session = Depends(get_db)):
    data = s.create_class_section(db, payload)
    return build_response(201, None, "Tạo mới lớp học thành công", data)


@app.get("/class-sections/{section_id}")
def get_class_by_id(section_id: int, db: Session = Depends(get_db)):
    data = s.get_class_section_by_id(section_id, db)
    if not data:
        raise HTTPException(
            status_code=404,
            detail={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Không tìm thấy lớp học phần",
            },
        )
    return build_response(201, None, "Lấy lớp học thành công", data)


@app.put("/class-sections/{section_id}")
def update_class(section_id: int, payload: ClassUpdate, db: Session = Depends(get_db)):
    updated_class = s.update_class_section(section_id, payload, db)
    return build_response(200, None, "Update lớp học thành công", updated_class)


@app.delete("/class-sections/{section_id}")
def delete_class(section_id: int, db: Session = Depends(get_db)):
    deleted_class = s.delete_class_section(section_id, db)
    return build_response(200, None, "Xóa lớp học thành công", deleted_class)
