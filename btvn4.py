from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

existing_emails = {"existing@gmail.com"}

class StudentRegisterSchema(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str

@app.post("/students", status_code=status.HTTP_21)
async def register_student(student: StudentRegisterSchema):
    if student.email in existing_emails:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã tồn tại trong hệ thống"
        )
    
    existing_emails.add(student.email)
    
    return {
        "message": "Đăng ký học viên thành công",
        "data": student.dict()
    }