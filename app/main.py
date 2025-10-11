#!/usr/bin/env python3

import os
import pandas as pd
from pathlib import Path
from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.collection import Collection

# MongoDB connection parameters from environment variables
MONGO_HOST = os.getenv("MONGO_HOST", "mongodb")
MONGO_USER = os.getenv("MONGO_USER", "root")
MONGO_PASS = os.getenv("MONGO_PASS", "changeme")
MONGO_PORT = os.getenv("MONGO_PORT", "27017")
MONGO_DB = os.getenv("MONGO_DB", "air-quality")

 # Number of records to process in each chunk
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 5000))

# Dataset paths (inside the Docker container)
STATIONS_CSV = Path("/app/dataset/stations.csv")
MEASUREMENTS_DIR = Path("/app/dataset/measurements/")

# Construct MongoDB URI string from environment variables
MONGO_URI = f"mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}"

def mongoimport(filepath: Path, collection: Collection):
    print(f"Importing file: {filepath.name}")
    total_records = 0
    chunk_iterator = pd.read_csv(filepath, chunksize=CHUNK_SIZE)
    for i, df_chunk in enumerate(chunk_iterator):
        payload = df_chunk.to_dict(orient='records')
        collection.insert_many(payload)
        total_records = total_records + len(payload)
        print(f"  Imported chunk {i + 1} with {len(payload)} records.")
    print(f"Finished importing {total_records} records from {filepath.name}.")

def main():
    print("Starting MongoDB import process...")
    with MongoClient(MONGO_URI) as client:
        db = client[MONGO_DB]

        # --- 1. Import stations ---
        print("=== Step 1: Importing stations ===")
        stations_coll = db["stations"]
        print("Creating index on 'station_id'...")
        stations_coll.create_index([("station_id", ASCENDING)], name="station_id_idx")
        mongoimport(STATIONS_CSV, stations_coll)

        # --- 2. Import measurements ---
        print("=== Step 2: Importing measurements ===")
        measurements_coll = db["measurements"]
        print("Creating index on 'station_id'...")
        measurements_coll.create_index([("station_id", ASCENDING)], name="station_id_idx")
        measurement_files = list(MEASUREMENTS_DIR.glob("*.csv"))
        for filepath in measurement_files:
            mongoimport(filepath, measurements_coll)

    print("MongoDB import process completed.")

if __name__ == "__main__":
    main()