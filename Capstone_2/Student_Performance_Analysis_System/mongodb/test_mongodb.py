
from app.mongodb_connection import get_mongodb_connection


def main():
    client = None

    try:
        client, db = get_mongodb_connection()

        collection = db["student_feedback"]

        feedback = collection.find({}, {"_id": 0})

        print("\n===== STUDENT FEEDBACK REPORT =====")

        for item in feedback:
            print(
                item["student_name"],
                "| Rating:", item["rating"],
                "| Sentiment:", item["sentiment"]
            )

        print("\n===== END OF REPORT =====")

    except Exception as error:
        print("MONGODB ERROR:", error)

    finally:
        if client:
            client.close()


if __name__ == "__main__":
    main()
