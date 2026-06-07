from fastapi import FastAPI, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient

app = FastAPI()

# MongoDB connection
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["college_db"]
students = db["students"]

@app.post("/transaction")
async def mongo_transaction():
    try:
        async with await client.start_session() as session:
            async with session.start_transaction():

                await students.insert_one(
                    {"name": "Temp", "age": 20, "course": "ML"},
                    session=session
                )

                await students.update_one(
                    {"name": "Guru"},
                    {"$set": {"course": "AI"}},
                    session=session
                )

        return {"message": "Transaction completed successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
