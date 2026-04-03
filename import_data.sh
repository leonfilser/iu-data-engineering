#!/bin/bash
set -e

# MongoDB container configuration (environment variables)
MONGO_HOST="mongodb"
MONGO_USER="root"
MONGO_PASS="changeme" # Should be changed in production --> use docker secrets or .env file!
MONGO_PORT="27017"
MONGO_DB="air-quality"
CHUNK_SIZE="5000"
RESET_DB="true" # Set to "true" to drop existing database before import (for testing purposes)

# Import script configuration
IMPORTSCRIPT_IMAGE="leonfilser/iu-data-engineering-importscript:latest"

echo "Checking if MongoDB container '${MONGO_HOST}' is running..."

if docker ps --format '{{.Names}}' | grep -qw "${MONGO_HOST}"; then
    echo "MongoDB container '${MONGO_HOST}' is running. Proceeding with data import. This may take a few minutes..."

    # Run the import script container with necessary environment variables
    docker run --rm -t \
        -e MONGO_HOST="${MONGO_HOST}" \
        -e MONGO_PORT="${MONGO_PORT}" \
        -e MONGO_DB="${MONGO_DB}" \
        -e MONGO_USER="${MONGO_USER}" \
        -e MONGO_PASS="${MONGO_PASS}" \
        -e CHUNK_SIZE="${CHUNK_SIZE}" \
        -e RESET_DB="${RESET_DB}" \
        --network container:${MONGO_HOST} \
        "${IMPORTSCRIPT_IMAGE}"

    import_exit_code=$? # Capture the exit code of the import script

    if [ ${import_exit_code} -eq 0 ]; then
        echo "Data import process finished successfully."
    else
        echo "Data import failed with exit code ${import_exit_code}. Check the container logs for details."
    fi
    exit $import_exit_code # Exit with the same code as the import script

else
    echo "Error: MongoDB container '${MONGO_HOST}' seems to be not running."
    echo "Please start the MongoDB container before running the import script using the docker-compose.yml."
    exit 1
fi