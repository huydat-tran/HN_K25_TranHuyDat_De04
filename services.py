from sqlalchemy.orm import Session
from schemas import ClassCreate
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from model import ClassModel


def get_class_section_by_id(section_id: int, db: Session):
    return db.query(ClassModel).filter(ClassModel.id == section_id).first()


def get_class_sections(db: Session):
    return db.query(ClassModel).all()


def create_class_section(db: Session, payload: ClassCreate):
    new_class = ClassModel(**payload.model_dump())
    db.add(new_class)

    try:
        db.commit()
        db.refresh(new_class)
        return new_class
    except Exception:
        db.rollback()
        raise Exception("Lỗi xảy ra khi tạo mới class")


def get_class_by_name(keyword: str, db: Session):
    return (
        db.query(ClassModel).filter(ClassModel.subject_name.ilike(f"%{keyword}%")).all()
    )


def update_class_section(section_id: int, payload: ClassCreate, db: Session):
    existing_class = get_class_section_by_id(section_id, db)
    if not existing_class:
        raise HTTPException(
            status_code=404,
            detail={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Không tìm thấy lớp học phần",
            },
        )

    update_data = payload.model_dump()

    for key, value in update_data.items():
        setattr(existing_class, key, value)

    try:
        db.commit()
        return update_data
    except Exception:
        db.rollback()
        raise Exception("Lỗi xảy ra khi đang sửa class")


def delete_class_section(section_id: int, db: Session):
    existing_class = get_class_section_by_id(section_id, db)
    if not existing_class:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={
                "statusCode": status.HTTP_404_NOT_FOUND,
                "error": "Not Found",
                "message": "Không tìm thấy lớp học phần",
            },
        )

    delete_class = existing_class

    try:
        db.delete(existing_class)
        db.commit()
        return delete_class
    except Exception:
        raise Exception("Lỗi xảy ra khi đang xóa")
