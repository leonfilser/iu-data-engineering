# DLBDSEDE02 - Data Engineering Project

This repository contains the project developed as part of the Data Engineering course (DLBDSEDE02) at the IU International University.

The aim of this project was to develop a data ingestion pipeline for environmental sensor data.  
This was accomplished by implementing a Python-based ingestion script embedded in a Docker container to ensure reproducibility and portability.  
As the backend solution, a containerized MongoDB instance was used, since MongoDB offers several advantages such as flexible schema design, efficient handling of semi-structured data, and native support for indexing and aggregation operations.

---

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
4. Add execution permission to `import_data.sh`:  
   ```bash
   chmod +x import_data.sh
   ```

---

### Automated Import
1. Start the MongoDB container:  
   ```bash
   docker compose up -d
   ```
2. Start the ingestion pipeline:  
   ```bash
   ./import_data.sh
   ```
3. Verify that the MongoDB container is running before continuing.  
4. Run the prebuilt import script image:  
   [leonfilser/iu-data-engineering-importscript](https://hub.docker.com/r/leonfilser/iu-data-engineering-importscript)  
5. After data import, the ingestion container is automatically removed.  

> **Note:** The dataset is already included in the import script image.

---

### Manual Usage
If you want to run the import manually:

```bash
docker run --rm -t     -e MONGO_HOST="mongodb"     -e MONGO_USER="root"     -e MONGO_PASS="changeme"     -e MONGO_PORT="27017"     -e MONGO_DB="air-quality"     --network mongo-net     leonfilser/iu-data-engineering-importscript
```

---

### Environment Variables

| Variable   | Default     | Description                                                |
|:-----------|:------------|:-----------------------------------------------------------|
| MONGO_HOST | mongodb     | Hostname or container name of the MongoDB instance.        |
| MONGO_USER | root        | MongoDB username for authentication.                       |
| MONGO_PASS | changeme    | MongoDB password for authentication.                       |
| MONGO_PORT | 27017       | Port on which MongoDB is accessible.                       |
| MONGO_DB   | air-quality | Name of the MongoDB database used for data import.         |
| CHUNK_SIZE | 5000        | Number of records to be processed per batch during import. |

---

## Additional Information

### Technologies Used
- **MongoDB** — NoSQL database for sensor data  
- **Python** — Batch-based data ingestion  
- **Docker & Docker Compose** — Containerization and orchestration  
- **Git / GitHub** — Version control  
- **WSL2** — Linux environment for Windows

---

### Data Source
[Air Quality Madrid Dataset (Kaggle)](https://www.kaggle.com/datasets/decide-soluciones/air-quality-madrid)
- CSV files containing air quality data from multiple measurement stations in Madrid  
- Includes `stations.csv` and yearly measurement files (`madrid_2001.csv` … `madrid_2018.csv`)  
- Pollutants include O₂, NO₂, CO, SO₂, and others  

---

### Project Structure
```
.
├── app/
│   ├── dataset/
│   │   ├── stations.csv
│   │   └── measurements/
│   │       ├── madrid_2001.csv
│   │       ├── madrid_2002.csv
│   │       ├── ...
│   │       └── madrid_2018.csv
│   ├── buildnpublish.sh
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   └── import_data.sh
├── docker-compose.yml
└── README.md
```