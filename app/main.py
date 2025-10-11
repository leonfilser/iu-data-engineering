#!/usr/bin/env python3

# Imports necessary modules for file handling, data processing, and MongoDB interaction
import os
import pandas as pd
from pathlib import Path
from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.collection import Collection

# --- Configuration section ---

# Retrieve MongoDB connection parameters from environment variables (with defaults for local testing)
MONGO_HOST = os.getenv("MONGO_HOST", "mongodb")
MONGO_USER = os.getenv("MONGO_USER", "root")
MONGO_PASS = os.getenv("MONGO_PASS", "changeme")
MONGO_PORT = os.getenv("MONGO_PORT", "27017")
MONGO_DB = os.getenv("MONGO_DB", "air-quality")

# Define how many records should be read and inserted into MongoDB per iteration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 5000))

# Define dataset paths (expected inside the container filesystem)
STATIONS_CSV = Path("/app/dataset/stations.csv")
MEASUREMENTS_DIR = Path("/app/dataset/measurements/")

# Construct the MongoDB connection URI
MONGO_URI = f"mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}"

# --- Function definitions ---

def mongoimport(filepath: Path, collection: Collection):
    """
    Reads CSV files in chunks and inserts data into a specified MongoDB collection.
    Uses chunked processing to handle large datasets efficiently.
    """
    print(f"Importing file: {filepath.name}")
    total_records = 0

    # Read CSV file in chunks
    chunk_iterator = pd.read_csv(filepath, chunksize=CHUNK_SIZE)

    # Iterate through each chunk and insert into MongoDB
    for i, df_chunk in enumerate(chunk_iterator):
        payload = df_chunk.to_dict(orient='records')
        collection.insert_many(payload)
        total_records = total_records + len(payload)
        print(f"  Imported chunk {i + 1} with {len(payload)} records.")

    print(f"Finished importing {total_records} records from {filepath.name}.")


def main():
    """
    Main entry point: connects to MongoDB and imports both station and measurement datasets.
    Creates indexes on station_id for faster query performance.
    """
    print("Starting MongoDB import process...")

    # Connect to MongoDB using context manager (ensures automatic cleanup)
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

        # Iterate through all measurement CSV files in the directory
        measurement_files = list(MEASUREMENTS_DIR.glob("*.csv"))
        for filepath in measurement_files:
            mongoimport(filepath, measurements_coll)

    print("MongoDB import process completed.")

# Run main() only when executed as a script (not when imported as a module)
if __name__ == "__main__":
    main()