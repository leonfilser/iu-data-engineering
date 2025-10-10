# DLBDSEDE02 - Data Engineering Project

This repository contains the code developed for the Data Engineering course (DLBDSEDE02) at the IU International University.

The project demonstrates a containerized data ingestion pipeline for environmental sensor data (Air Quality in Madrid). The data is imported into a MongoDB database using a Python based ingestion script packaged in a Docker image to ensure reproducibility and portability.

---

## Technologies Used
- **MongoDB** - NoSQL database for sensor data
- **Python** - Data ingestion in batches
- **Docker & Docker Compose** - Containerization
- **Git / GitHub** - Version control
- **WSL** - Windows Subsystem for Linux

## Data Source
https://www.kaggle.com/datasets/decide-soluciones/air-quality-madrid
- CSV Files that contain air quality data from multiple measurement stations in madrid
- `stations.csv`
- Includes O₂, NO₂, CO, SO₂ and other pollutants

## Usage
### Prerequisities:
This project is designed for Linux or WSL environments.
1. Install Docker and Docker Compose: https://docs.docker.com/engine/install/
2. Install GIT: https://github.com/git-guides/install-git
3. Clone this repository: git clone https://github.com/leonfilser/iu-data-engineering.git

1. Add execution permissions to `setup.sh`:
   ```bash
   chmod +x setup.sh
   ```
2. Run the setup script:
   ```bash
   ./setup.sh
   ```

This will:
1. Start MongoDB within Docker via `docker-compose.yml`
2. Build the ingestion image
3. Start the ingestion process
4. Remove the ingestion container after data import

## Manual Usage
1. Start MongoDB via Docker Compose:
   ```bash
   docker compose up -d
   ```
2. Run the import container manually (optional customization via environment variables):
   ```bash
   docker run --rm -t
        -e MONGO_HOST="mongodb"
        -e MONGO_PORT="27017"
        -e MONGO_DB="air-quality"
        -e MONGO_USER="root"
        -e MONGO_PASS="changeme"
        --network your_docker_network
        your_import_image
   ```

# Environment Variables

| Variable   | Default     | Description                                                |
|:-----------|:------------|:-----------------------------------------------------------|
| MONGO_HOST | mongodb     | Hostname or container name of the MongoDB instance.        |
| MONGO_PORT | 27017       | Port on which MongoDB is accessible.                       |
| MONGO_DB   | air-quality | Name of the MongoDB database used for data import.         |
| MONGO_USER | root        | MongoDB username for authentication.                       |
| MONGO_PASS | changeme    | MongoDB password for authentication.                       |
| CHUNK_SIZE | 5000        | Number of records to be processed per batch during import. |

# Project Structure
```
.
├── dataset/
│   ├── stations.csv
│   └── measurements/
│       ├── 2017.csv
│       ├── 2018.csv
│       └── ...
├── docker-compose.yml
├── Dockerfile
├── setup.sh
├── main.py
└── README.md
```