# mongodb_songs.py
# Inserts the music store dataset into MongoDB Atlas (MusicDB.Songs)
# and demonstrates CRUD operations via pymongo
# Connection string should be set via MONGO_URI environment variable or edited below

import os
from pymongo import MongoClient

MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb+srv://<username>:<password>@cluster0.at53tnn.mongodb.net/?appName=Cluster0"
)

client = MongoClient(MONGO_URI)
db = client["MusicDB"]
collection = db["Songs"]


def insert_songs():
    songs = [
        {"SongID": "S001", "Title": "Shape of You",        "Artist": "Ed Sheeran",    "Genre": "Pop",         "ReleaseDate": "2017-01-06", "Price": 1.29},
        {"SongID": "S002", "Title": "Blinding Lights",     "Artist": "The Weeknd",    "Genre": "Pop",         "ReleaseDate": "2019-11-29", "Price": 1.29},
        {"SongID": "S003", "Title": "Bad Guy",              "Artist": "Billie Eilish", "Genre": "Alternative", "ReleaseDate": "2019-03-29", "Price": 1.29},
        {"SongID": "S004", "Title": "Bohemian Rhapsody",   "Artist": "Queen",         "Genre": "Rock",        "ReleaseDate": "1975-10-31", "Price": 1.99},
        {"SongID": "S005", "Title": "Imagine",              "Artist": "John Lennon",   "Genre": "Rock",        "ReleaseDate": "1971-10-11", "Price": 1.49},
        {"SongID": "S006", "Title": "One More Time",        "Artist": "Daft Punk",     "Genre": "Electronic",  "ReleaseDate": "2000-11-30", "Price": 1.29},
        {"SongID": "S007", "Title": "Hotel California",    "Artist": "Eagles",        "Genre": "Rock",        "ReleaseDate": "1976-12-08", "Price": 1.79},
        {"SongID": "S008", "Title": "Smells Like Teen Spirit", "Artist": "Nirvana",   "Genre": "Grunge",      "ReleaseDate": "1991-09-10", "Price": 1.29},
        {"SongID": "S009", "Title": "Hey Jude",            "Artist": "The Beatles",   "Genre": "Rock",        "ReleaseDate": "1968-08-26", "Price": 1.49},
        {"SongID": "S010", "Title": "Thriller",            "Artist": "Michael Jackson","Genre": "Pop",        "ReleaseDate": "1982-11-30", "Price": 1.99},
    ]
    result = collection.insert_many(songs)
    print(f"Inserted {len(result.inserted_ids)} documents")

def get_all_songs():
    print("Pop songs:")
    for song in collection.find({"Genre": "Pop"}, {"_id": 0}):
        print(song)

def update_song(song_id, new_price):
    collection.update_one({"SongID": song_id}, {"$set": {"Price": new_price}})
    print(f"After update {song_id}:")
    print(collection.find_one({"SongID": song_id}, {"_id": 0}))

def delete_song(song_id):
    collection.delete_one({"SongID": song_id})
    print(f"Deleted {song_id}")

if __name__ == "__main__":
    insert_songs()
    get_all_songs()
    update_song("S002", 1.49)
    delete_song("S009")
