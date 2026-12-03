
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_mongodb_connection():
    """Connect to the student feedback database."""

    client = MongoClient(
        os.getenv("MONGO_URI", "mongodb://localhost:27017/"),
        serverSelectionTimeoutMS=5000
    )

    client.admin.command("ping")

    db = client["student_performance_feedback"]

    return client, db

def get_student_feedback():
    """Retrieve all student feedback from MongoDB."""

    client, db = get_mongodb_connection()

    try:
        collection = db["student_feedback"]

        records = list(
            collection.find({}, {"_id": 0})
        )

        return records

    finally:
        client.close()



if __name__ == "__main__":
    try:
        client, db = get_mongodb_connection()

        print("MongoDB connection successful!")

        collection = db["student_feedback"]

        print(
            "Total feedback records:",
            collection.count_documents({})
        )

        client.close()

    except Exception as error:
        print("MongoDB connection failed:", error)
