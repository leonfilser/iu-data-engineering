#!/bin/bash

mongodb_container_name="mongodb"
import_image_name="ingest-data:latest"

echo "Starting import script"
echo "Checking preconditions"
echo "--------------------------------"
echo "Checking if MongoDB container is running..."

if docker ps --format '{{.Names}}' | grep -qw mongodb; then
    return true
else
    return false
fi

import_image_exists() {
    if docker images --format '{{.Repository}}:{{.Tag}}' | grep -qw 'ingest-data:latest'; then
        return true
    else
        return false
    fi
}

echo "building image"

docker build -t ingest-data:latest ${PWD}

echo "build completed"

docker run --rm \
    -v ${PWD}/dataset:/app/dataset:ro \
    --network mongo \
    ingest-data:latest