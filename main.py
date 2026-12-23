import sqlite3
from schemas import Student
from fastapi import FastAPI
from fastapi.security import HTTPBasic, HTTPBasicCredentials
app=FastAPI()
security = HTTPBasic()
from fastapi import Depends, HTTPException, status
import secrets
def verify_user(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username=secrets.compare_digest(
        credentials.username, "admin"
    )
    correct_password=secrets.compare_digest(
        credentials.password, "python123"
    )
    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    return credentials.username
def create_database():
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER
        )
    """)
    conn.commit()
    conn.close()
create_database()
@app.get("/", dependencies=[Depends(verify_user)])
def home():
    return {"message": "Welcome to Python Application Development"}
@app.post("/students")
def add_student(student: Student):
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        (student.name, student.age)
    )
    conn.commit()
    conn.close()
    return {"message": "Student added successfully"}
def get_students():
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM students")
    students=cursor.fetchall()
    conn.close()
    return {"students": students}
@app.put("/students/{student_id}")
def update_student(student_id: int, name: str, age: int):
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()
    cursor.execute(
        "UPDATE students SET name=?, age=? WHERE id=?",
        (name, age, student_id)
    )
    conn.commit()
    conn.close()
    return {"message": "Student updated successfully"} 
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()
    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )
    conn.commit()
    conn.close()
    return {"message": "Student deleted successfully"}