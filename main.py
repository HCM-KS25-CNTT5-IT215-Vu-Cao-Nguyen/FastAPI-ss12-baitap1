from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, SessionLocal, enige
from models import Student
from service import delete_student_service

Base.metadata.create_all(bind = enige)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = delete_student_service(db, student_id)

    return {
        "status": "success",
        "message": "Xoá sinh viên thành công",
        "data": student
    }

