from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["investing_recomandation_app"] # MongoDB database
users_collection = db["user_data"]  # Collection of users

# Get the username from input
name = input("Please choose user name:  ")
user_data = users_collection.find_one({"name": name})

if user_data is None:
    print("User not found in the database!")
    exit()
else:
    print("found", user_data["name"])