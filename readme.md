# Loan Showcase POC

**Proof of Concept (POC)** for a loan application processing system.

This project demonstrates a simple microservices architecture using Kafka, FastAPI, and PostgreSQL.

---

## Project Structure

```
.
├── flyway/                  # SQL migrations for PostgreSQL
├── main_service/            # Main loan processing service
│   ├── app.py
│   ├── requirements.txt
│   ├── rules.yaml           # Validation rules
│   └── Dockerfile
├── producer/                # Producer for sending test loan applications
│   ├── send_example.py
│   ├── requirements.txt
│   └── Dockerfile
├── services/                # Microservices for enrichment and notifications
│   ├── credit_enrichment/
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── customer_enrichment/
│   ├── income_enrichment/
│   ├── notification_service/
│   └── scoring_service/
└── docker-compose.yml       # Orchestration of all services
```

---

## Services Description

- **main_service** – Reads loan requests from Kafka topic, validates them using rules from `rules.yaml`, and stores them in the database.
  - Invalid requests → sent as notifications to `notification_service`.  
  - Valid requests → sent to `scoring_service` for further processing.

- **credit_enrichment** – Provides credit score information for a customer.
- **customer_enrichment** – Provides customer information (e.g., former prisoner status).
- **income_enrichment** – Provides customer income information.
- **notification_service** – Receives notifications for rejected loan requests.
- **scoring_service** – Receives valid loan requests for further scoring.
- **producer** – Simple script to send test loan requests to Kafka topic.

---

## Requirements

- Docker & Docker Compose
- Python 3.12+
- Local ports:
  - PostgreSQL: 5432
  - Kafka: 9092
  - FastAPI services: 8000–8005 (as defined in compose)

---

## Running the Project

### Start all services

```bash
docker compose up --build postgres flyway kafka credit_enrichment income_enrichment customer_enrichment scoring_service notification_service main_service
```

### Run the producer to send test messages

```bash
docker compose up --build producer
```

---

## Development and Code Checks

For local development, use:

- **Ruff** – linting and formatting
- **Mypy** – static type checking

### Installation

```bash
pip install ruff mypy
```

### Usage

- **Ruff (lint & fixable issues)**

```bash
ruff check --fix
```

- **Mypy (type checking)**

```bash
mypy main_service
```

---

## Notes

- This project is a **POC**, some parts are not production-ready.  
- Kafka topic `loan-requests` is created automatically when Kafka starts.  
- All services are simple FastAPI endpoints for demonstration purposes.

---

## Author

Robert

