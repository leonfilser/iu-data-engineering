#!/usr/bin/env python3
import pandas as pd
from pymongo import MongoClient

print("Hello from inside Docker 🐳")

# ---- settings ----
csv_file = "stations.csv"          # path to your CSV file
db_name = "air_quality"            # new database
collection_name = "stations"       # new collection
mongo_uri = "mongodb://localhost:27017"  # adjust if needed
# ------------------

# connect
client = MongoClient(mongo_uri)
db = client[db_name]
collection = db[collection_name]

# read csv
df = pd.read_csv(csv_file)

# insert into mongodb
data = df.to_dict(orient="records")
collection.insert_many(data)

print(f"Inserted {len(data)} documents into {db_name}.{collection_name}")