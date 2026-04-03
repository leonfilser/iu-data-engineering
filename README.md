# DLBDSEDE02 - Data Engineering Project

This repository contains the project developed as part of the Data Engineering course (DLBDSEDE02) at the IU International University.

The aim of this project was to develop a data ingestion pipeline for environmental sensor data. This was accomplished by implementing a Python-based ingestion script embedded in a Docker container to ensure reproducibility and portability. As the backend solution, a containerized MongoDB instance was used, since MongoDB offers several advantages such as flexible schema design, efficient handling of semi-structured data, and native support for indexing and aggregation operations.

This project intentionally keeps the ingestion pipeline simple and focuses on reliable batch import into MongoDB.  
The current version includes basic prechecks, basic error handling during CSV processing and insertion, and a simple validation step that compares CSV row counts with the number of inserted MongoDB documents.

However, the pipeline still does not perform advanced content validation, schema enforcement, or data transformation. For example, dates are not converted into MongoDB date types and coordinate fields (lat, long) are not further processed.

Nevertheless, these improvements could be implemented in future versions.

## Usage

### Prerequisites
This project is designed for Linux or WSL2 environments.

1. Install Docker and Docker Compose:  
   https://docs.docker.com/engine/install/  
2. Install Git:  
   https://github.com/git-guides/install-git  
3. Clone this repository:  
   ```bash
   git clone https://github.com/leonfilser/iu-data-engineering.git
   ```
4. Change directory to `iu-data-engineering` and add execution permission to `import_data.sh`:  
   ```bash
   chmod +x import_data.sh
   ```

### Start Data Ingestion
1. Start the MongoDB container:  
   ```bash
   docker compose up -d
   ```
2. Start the ingestion pipeline:  
   ```bash
   ./import_data.sh
   ```

The `import_data.sh` script will:
- Verify that the MongoDB container is running before continuing.
- Run the prebuilt import script image [leonfilser/iu-data-engineering-importscript](https://hub.docker.com/r/leonfilser/iu-data-engineering-importscript) while using preconfigured environment variables (see below for a list of env variables)
- Remove the ingestion container after data import 

**Note:** The dataset is already included in the import script image and doesn't need to be imported separately

### Manual Usage
If you want to run the import manually:

```bash
docker run --rm -t \
   -e MONGO_HOST="mongodb" \
   -e MONGO_USER="root" \
   -e MONGO_PASS="changeme" \
   -e MONGO_PORT="27017" \
   -e MONGO_DB="air-quality" \
   -e CHUNK_SIZE="5000" \
   -e RESET_DB="false" \
   --network container:mongodb \
   leonfilser/iu-data-engineering-importscript
```

### Validation and manual verification

The import script performs a basic validation after inserting a CSV file by comparing the rows of a CSV to the number of documents inserted into the database.
For an additional manual validation step, you can connect to the Mongo shell inside the MongoDB container and verify the document counts yourself:

```shell
# Connect to the MongoDB container
docker exec -it mongodb mongosh

# Authenticate as root user
use admin
db.auth("root", "changeme")

# Perform the actual queries
use air-quality
db.stations.countDocuments({}) # --> gives you the total number of stations in the database; should be = 24
db.measurements.countDocuments({}) # --> gives you the total number of measurements in the database; should be = 3808224
```

### Environment Variables

| Variable   | Default     | Description                                                         |
|:-----------|:------------|:--------------------------------------------------------------------|
| MONGO_HOST | mongodb     | Hostname or container name of the MongoDB instance.                 |
| MONGO_USER | root        | MongoDB username for authentication.                                |
| MONGO_PASS | changeme    | MongoDB password for authentication.                                |
| MONGO_PORT | 27017       | Port on which MongoDB is accessible.                                |
| MONGO_DB   | air-quality | Name of the MongoDB database used for data import.                  |
| CHUNK_SIZE | 5000        | Number of records to be processed per batch during import.          |
| RESET_DB   | false       | DANGER! Drops everything and resets the whole DB. For testing only! |

## Additional Information

### Technologies Used
- **MongoDB** - NoSQL database for sensor data  
- **Python** - Batch-based data ingestion  
- **Docker & Docker Compose** - Containerization and orchestration  
- **Git / GitHub** - Version control  
- **WSL2** - Linux environment for Windows

### Data Source
[Air Quality Madrid Dataset (Kaggle)](https://www.kaggle.com/datasets/decide-soluciones/air-quality-madrid)
- CSV files containing air quality data from multiple measurement stations in Madrid
- Includes one `stations.csv` with information about the measurement stations and the actual yearly measurement files that include the actual data (`madrid_2001.csv` … `madrid_2018.csv`)