
from fastapi import FastAPI
from aggregation import avg_age

app = FastAPI()

@app.get("/students/average-age")
async def get_average_age():
    return await avg_age()
