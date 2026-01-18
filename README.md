# Distributed Log Pipeline (Kafka + Spark)

## Overview
A scalable data engineering pipeline that ingests real-time logs, processes them with Apache Spark, and filters critical errors. Built with a microservices architecture using Docker.

## Tech Stack
* **Ingestion:** Apache Kafka & Zookeeper
* **Processing:** Apache Spark (Structured Streaming)
* **Containerization:** Docker & Docker Compose
* **Language:** Python (PySpark)

## Architecture
[Producer] -> [Kafka Topic] -> [Spark Processor] -> [Console Output]

## How to Run
```bash
docker-compose up --build


