
from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
students = db["students"]

def average_age():
    pipeline = [
        {"$match": {"active": True}},
        {"$group": {"_id": None, "avgAge": {"$avg": "$age"}}}
    ]
    result = list(students.aggregate(pipeline))
    return result

if __name__ == "__main__":
    print("Average age result:")
    print(average_age())
