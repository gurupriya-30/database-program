from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)
client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
collection = db["students"]
@app.route("/create", methods=["GET"])
def create_collection():
    db.create_collection("students")
    return "Collection created"
