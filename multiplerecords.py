from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)   # ✅ DEFINE FIRST

client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
collection = db["students"]

@app.route("/insert_many", methods=["POST"])
def insert_many():
    data = request.json
    collection.insert_many(data)
    return "Multiple records inserted"

if __name__ == "__main__":
    app.run(debug=True)
