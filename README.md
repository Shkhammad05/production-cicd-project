# Enterprise Production-Grade FastAPI CI/CD Pipeline

Standardized microservice architecture engineered to demonstrate cloud-native deployment patterns, multi-stage containerization, and continuous integration governance.

## Core Technology Stack
* **Backend Framework:** FastAPI (Asynchronous Python ASGI Engine)
* **Data Layer:** SQLite (Local Persistence) / Managed SQL Capabilities
* **Container Orchestration:** Docker / Docker Compose
* **Automation Automation Plane:** GitHub Actions
* **Target Cloud Runtime Host:** Azure App Service (Containers Linux Web App)

## Local Development Workflows
To spin up the entire multi-service stack locally with persistent storage volumes active, run:
```bash
docker compose up -d --build