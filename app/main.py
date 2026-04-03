#!/usr/bin/env python3

# Imports necessary modules for file handling, data processing, and MongoDB interaction
import os
import sys
import pandas as pd
from pathlib import Path
from pymongo import MongoClient, ASCENDING
from pymongo.collection import Collection


# ----- Configuration section -----
# Retrieve MongoDB connection parameters from environment variables (with defaults for local testing)
MONGO_HOST = os.getenv("MONGO_HOST", "mongodb")
MONGO_USER = os.getenv("MONGO_USER", "root")
MONGO_PASS = os.getenv("MONGO_PASS", "changeme")
MONGO_PORT = os.getenv("MONGO_PORT", "27017")
MONGO_DB = os.getenv("MONGO_DB", "air-quality")

# Define how many records should be read and inserted into MongoDB per iteration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 5000))

# Determine whether to reset the database before import (for testing purposes)
RESET_DB = os.getenv("RESET_DB", "false").lower() == "true"

# Define dataset paths (expected inside the container filesystem)
STATIONS_CSV = Path("/app/dataset/stations.csv")
MEASUREMENTS_DIR = Path("/app/dataset/measurements/")

# Construct the MongoDB connection URI
MONGO_URI = f"mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}"


# ----- Function definitions -----
def mongoimport(filepath: Path, collection: Collection) -> int:
    """
    Reads CSV files in chunks and inserts data into a specified MongoDB collection.
    Uses chunked processing to handle large datasets efficiently.
    Returns the total number of rows read from the CSV file for validation purposes.
    """
    csv_rows = 0  # Counts total rows in the CSV file; used for validation

    print(f"Importing file '{filepath.name}'...")

    # Read CSV file in chunks
    try:
        # on_bad_lines="warn" skips malformed lines but logs a warning instead of failing hard
        chunk_iterator = pd.read_csv(filepath, chunksize=CHUNK_SIZE, on_bad_lines="warn")
    except Exception as e:
        print(f"Error reading '{filepath.name}': {e}")
        raise

    # Iterate through each chunk and insert into MongoDB
    for i, df_chunk in enumerate(chunk_iterator):

        csv_rows += len(df_chunk)

        # Convert DataFrame chunk to list of dictionaries for MongoDB insertion
        try:
            payload = df_chunk.to_dict(orient="records")
        except Exception as e:
            print(f"Error converting chunk {i + 1} from '{filepath.name}' to dict: {e}")
            continue

        # Insert chunk into MongoDB collection
        try:
            collection.insert_many(payload, ordered=False)
        except Exception as e:
            print(f"Error inserting chunk {i + 1} from '{filepath.name}': {e}")
            continue

    print(f"Finished importing {csv_rows} records from '{filepath.name}'.")
    return csv_rows


# ----- Main execution flow -----
def main():
    """
    Main entry point: connects to MongoDB and imports both station and measurement datasets.
    Creates indexes on the station IDs for faster query performance.
    """
    print("Starting MongoDB import process...")

    # Performing prechecks

    # Check if stations CSV file exists
    if not STATIONS_CSV.exists():
        print(f"Error: stations file not found: {STATIONS_CSV}")
        sys.exit(1)

    # Gather all measurement CSV files
    measurement_files = sorted(MEASUREMENTS_DIR.glob("*.csv"))

    # Check if any measurement file exists
    if not measurement_files:
        print(f"Warning: no measurement CSV files found in {MEASUREMENTS_DIR}")
        sys.exit(1)

    # Importing the actual data

    # Connect to MongoDB using context manager (ensures automatic cleanup)
    with MongoClient(MONGO_URI) as client:

        # Reset database if configured to do so
        if RESET_DB:
            print(f"RESET_DB=true: Dropping database '{MONGO_DB}'")
            client.drop_database(MONGO_DB)

        # Access the specified database
        db = client[MONGO_DB]

        # --- 1. Import stations ---
        print("Step 1: Importing stations")

        # Create stations collection and import data
        print("Creating stations collection and importing data...")
        stations_coll = db["stations"]
        stations_coll_count_before_import = stations_coll.count_documents({})
        stations_in_csv = mongoimport(STATIONS_CSV, stations_coll)
        print("Stations import completed.")

        # Create index on station ID for faster queries
        print("Creating index on station ID...")
        try:
            stations_coll.create_index([("id", ASCENDING)], name="station_id_index", unique=True)
        except Exception as e:
            print(f"Error creating index on stations collection: {e}")

        # Validating the import
        print(f"Imported stations CSV file '{STATIONS_CSV.name}' to MongoDB.")
        print("Validating stations import...")
        stations_coll_count = stations_coll.count_documents({})
        stations_inserted = stations_coll_count - stations_coll_count_before_import

        if stations_in_csv != stations_inserted:
            print(f"WARNING: Inserted {stations_inserted} of {stations_in_csv} station entries.")
        else:
            print(f"Validation successful. Inserted {stations_inserted} of {stations_in_csv} station entries.")

        # --- 2. Import measurements ---
        print("Step 2: Importing measurements")

        # Create measurements collection and import data
        print("Creating measurements collection and importing data...")
        measurements_coll = db["measurements"]
        measurements_coll_count_before_import = measurements_coll.count_documents({})

        # Loop through all measurement files and import them one by one
        for filepath in measurement_files:
            measurements_in_csv = mongoimport(filepath, measurements_coll)

            # Validating the import
            print(f"Imported measurements CSV file '{filepath.name}' to MongoDB.")
            print("Validating measurements import...")
            measurements_coll_count = measurements_coll.count_documents({})
            measurements_inserted = measurements_coll_count - measurements_coll_count_before_import

            if measurements_in_csv != measurements_inserted:
                print(f"WARNING: Inserted {measurements_inserted} of {measurements_in_csv} measurement entries.")
                measurements_coll_count_before_import = measurements_coll_count
            else:
                print(f"Validation successful. Inserted {measurements_inserted} of {measurements_in_csv} measurement entries.")
                measurements_coll_count_before_import = measurements_coll_count

        try:
            measurements_coll.create_index([("station", ASCENDING)], name="station_id_index")
        except Exception as e:
            print(f"Error creating index on measurements collection: {e}")

    print("MongoDB import process completed.")

# Run main() only when executed as a script (not when imported as a module)
if __name__ == "__main__":
    main()