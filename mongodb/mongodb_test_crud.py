# mongodb_test_crud.py
# CRUD test for MongoDB Music Store — matches the terminal screenshot
# Run: python3 mongodb_test_crud.py

import os
from pymongo import MongoClient

MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb+srv://<username>:<password>@cluster0.at53tnn.mongodb.net/?appName=Cluster0"
)

client = MongoClient(MONGO_URI)
db = client["MusicDB"]
collection = db["Songs"]

print("=== Add test song M_TEST ===")
collection.insert_one({
    "SongID": "M_TEST",
    "Title": "Mongo Test",
    "Artist": "Mongo Tester",
    "Genre": "Test",
    "ReleaseDate": "2025-01-01",
    "Price": 0.99
})
print(collection.find_one({"SongID": "M_TEST"}, {"_id": 0}))

print("=== Update price to 1.49 ===")
collection.update_one({"SongID": "M_TEST"}, {"$set": {"Price": 1.49}})
print(collection.find_one({"SongID": "M_TEST"}, {"_id": 0}))

print("=== Delete M_TEST ===")
collection.delete_one({"SongID": "M_TEST"})
print("After delete:", collection.find_one({"SongID": "M_TEST"}))
