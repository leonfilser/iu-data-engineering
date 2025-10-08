# DLBDSEDE02 - Data Engineering Project

This repository contains the project developed for the **Data Engineering** course (DLBDSEDE02) at the **IU International University**.

The project demonstrates the ingestion of environmental sensor data (Air Quality in Madrid) into a **MongoDB** database using a **Dockerized data pipeline**.

---

## Technologies Used
- **Python 3.11**
- **MongoDB**
- **Docker & Docker Compose**
- **Git / GitHub**
- **WSL2 (Windows Subsystem for Linux)**
- **VS Code**

## Usage
### Prerequisities:
This guide is intended to be run on Linux or WSL.
1. Install Docker and Docker Compose: https://docs.docker.com/engine/install/
2. Install GIT: https://github.com/git-guides/install-git
3. Clone this repository: git clone https://github.com/leonfilser/iu-data-engineering.git

## Preparing the image
1. Add execution permissions to setup.sh:
2. ./setup.sh

This will:
1. Start MongoDB within Docker via the docker-compose.yml
2. Build the Ingestion Image
3. Start the Ingestion
4. Remove the Ingestion Container after all Date is imported

## Usage
1. Start MongoDB via Docker Compose: docker compose up -d
2. 



Data Source: https://www.kaggle.com/datasets/decide-soluciones/air-quality-madrid
- Description what the Dataset contains
- Includes O2 etc

# Project Structure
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

# Conclusion
This project demonstrates a containerized data ingestion pipeline for environmental data.
It highlights:

Efficient data import into MongoDB

Modular design using Docker Compose

Scalable structure for future data engineering extensions (ETL, visualization, etc.)

# Used Tools and Software
Tool	Purpose
VS Code	Code editing and debugging
WSL2	Linux environment on Windows
Docker	Containerization and orchestration
Git	Version control
Python	Data ingestion and transformation
MongoDB	NoSQL database for sensor data