#!/usr/bin/env python3

import os
import pandas as pd
from pymongo import MongoClient, ASCENDING, DESCENDING

# https://gist.github.com/jxub/f722e0856ed461bf711684b0960c8458

# Constants
STATIONS_CSV = "/app/dataset/stations.csv"
MEASUREMENTS_DIR = "/app/dataset/measurements/"
MONGO_URI = "mongodb://root:changeme@mongodb:27017"
DB_NAME = "air-quality"

# Global MongoDB client and database that gets closed in the finally block
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def mongoimport(csv_path: str, coll: str):

    chunk_iterator = pd.read_csv(csv_path, chunksize=10000)

    for i, df_chunk in enumerate(chunk_iterator):
        payload = df_chunk.to_dict(orient='records')
        coll.insert_many(payload)

# ---

def load_stations():
    coll_name = "stations"
    coll_index = "station_id"

    db[coll_name].create_index([(coll_index, ASCENDING)], name=coll_index)
    mongoimport(STATIONS_CSV, coll_name)


# Load and ingest all measurement CSV files in the specified directory using the mongoimport function
def load_measurements():
    coll_name = "measurements"
    coll_index = "station_id"

    db[coll_name].create_index([(coll_index, ASCENDING)], name=coll_index)

    for filename in os.listdir(MEASUREMENTS_DIR):
        if filename.endswith(".csv"):
            filepath = os.path.join(MEASUREMENTS_DIR, filename)
            mongoimport(filepath, "measurements")

try:
    load_stations()
    load_measurements()
finally:
    client.close()