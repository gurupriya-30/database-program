from pydantic import BaseModel, Field
from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
students = db["students"]

# Schema validation
class Student(BaseModel):
    name: str
    age: int = Field(gt=0)
    course: str
    active: bool = True

def insert_student(data: dict):
    student = Student(**data)      # validation
    students.insert_one(student.model_dump())  # ✅ FIX
    return "Inserted successfully"

if __name__ == "__main__":
    sample_data = {
        "name": "Guru",
        "age": 21,
        "course": "AI"
    }

    print(insert_student(sample_data))
