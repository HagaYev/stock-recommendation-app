from pymongo import MongoClient
from similarity_matrix import get_recommendation
import pandas as pd

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client["investing_recomandation_app"]  # Your database name
users_collection = db["user_data"]  # Collection where you store the users

# Get the username from input
name = input("Please choose user name:  ")
user_data = users_collection.find_one({"name": name})
while user_data==None:
    print("User not found in the database!")
    name = input("Please choose user name:  ")
    user_data = users_collection.find_one({"name": name})

# Path to the Excel file containing all stock data
ALL_STOCKS_PATH = r"C:\Users\hagay\PycharmProjects\Investing_Recomandation_Project\all_stock_data.xlsx"
all_stocks_df = pd.read_excel(ALL_STOCKS_PATH)

# Interactive menu
f = ""
while f != "ex":
    f = input('Choose "cos" for cosine model or "comb" for combined, exit with "ex": ')
    recomandation = get_recommendation(user_data, all_stocks_df, f)
    print(recomandation[:10])




