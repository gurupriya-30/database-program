
from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)   # ✅ MUST be here first

client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
collection = db["students"]

@app.route("/update_many", methods=["PUT"])
def update_many():
    collection.update_many(
        {"course": "AI"},
        {"$set": {"status": "active"}}
    )
    return "Updated successfully"

if __name__ == "__main__":
    app.run(debug=True)
