#!/usr/bin/env python3

import os
import pandas as pd
from pathlib import Path
from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.collection import Collection

# https://gist.github.com/jxub/f722e0856ed461bf711684b0960c8458

# Constants
STATIONS_CSV = Path("/app/dataset/stations.csv")
MEASUREMENTS_DIR = Path("/app/dataset/measurements/")
MONGO_URI = "mongodb://root:changeme@mongodb:27017"
DB_NAME = "air-quality"

def mongoimport(filepath: Path, collection: Collection):
    chunk_iterator = pd.read_csv(filepath, chunksize=10_000)
    for i, df_chunk in enumerate(chunk_iterator):
        payload = df_chunk.to_dict(orient='records')
        collection.insert_many(payload)

def main():
    with MongoClient(MONGO_URI) as client:
        db = client[DB_NAME]

        # --- Import stations ---
        stations_coll = db["stations"]
        stations_coll.create_index([("station_id", ASCENDING)], name="station_id_idx")
        mongoimport(STATIONS_CSV, stations_coll)

        # --- Import measurements ---
        measurements_coll = db["measurements"]
        measurements_coll.create_index([("station_id", ASCENDING)], name="station_id_idx")
        measurement_files = list(MEASUREMENTS_DIR.glob("*.csv"))
        for filepath in measurement_files:
            mongoimport(filepath, measurements_coll)

if __name__ == "__main__":
    main()