from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = {}      # in-memory storage: {id: {"name": ..., "mark": ...}}
next_id = 1


class Student(BaseModel):
    name: str
    mark: int


@app.get("/")
def read_root():
    return {"message": "Welcome to my first FastAPI app!"}


@app.get("/greet/{name}")
def greet_user(name: str):
    return {"message": f"Hello, {name}! Nice to meet you."}


@app.get("/students")
def get_students():
    return students


@app.post("/students")
def add_student(student: Student):
    global next_id
    students[next_id] = student.model_dump()
    new_id = next_id
    next_id += 1
    return {"message": "Student added", "id": new_id, "student": students[new_id]}


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    students[student_id] = student.model_dump()
    return {"message": "Student updated", "student": students[student_id]}


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    del students[student_id]
    return {"message": f"Student {student_id} deleted"}