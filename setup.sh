#!/bin/bash

# starts the mongodb container
docker compose up -d

# builds the docker python image for data ingestion
docker build -t ingest-data:latest ${PWD}/build

# waits for mongodb to be ready
sleep 10

# runs the data ingestion once and then removes the container
docker run --rm \
    -v ${PWD}/data:/app/data \
    -e MONGO_URI="mongodb://root:changeme@mongodb:27017/madrid_air_quality?authSource=admin" \
    --network mongo \
    ingest-data:latest