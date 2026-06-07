from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional

app = FastAPI()

client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client.university
students = db.students
