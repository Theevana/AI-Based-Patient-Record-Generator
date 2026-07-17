from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = client["patient_db"]
collection = db["records"]


# Save record
def save_record(record):
    collection.insert_one(record)


# Get all records
def get_all_records():
    return list(collection.find({}, {"_id": 0}))


# Search by patient name
def search_by_name(name):
    return list(collection.find(
        {"Patient Name": {"$regex": name, "$options": "i"}},
        {"_id": 0}
    ))


# Dashboard stats
def get_stats():
    total = collection.count_documents({})
    return {"total_records": total}