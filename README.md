# 🚀 FastAPI + PostgreSQL pgvector - Vector Similarity Search API

[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)
[![pgvector](https://img.shields.io/badge/pgvector-✓-success?style=for-the-badge)](https://github.com/pgvector/pgvector)

A production-ready vector similarity search API built with **FastAPI** and **PostgreSQL + pgvector extension**. Fully containerized with Docker for easy development and deployment.

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Usage Examples](#usage-examples)
- [Development](#development)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- ✅ **Vector Similarity Search** - Using PostgreSQL with pgvector extension
- ✅ **FastAPI** - High performance, easy to use, automatic API docs
- ✅ **Dockerized** - Complete containerization for development and production
- ✅ **SQLAlchemy** - Robust ORM with pgvector integration
- ✅ **Pydantic Models** - Request/response validation and serialization
- ✅ **Automatic Schema Initialization** - pgvector enabled on first run
- ✅ **Health Checks** - Database connectivity monitoring
- ✅ **Metadata Support** - Store additional JSON metadata with documents
- ✅ **Live Reload** - For development with Docker volumes
- ✅ **Interactive API Docs** - Swagger UI and ReDoc

## 🛠️ Tech Stack

- **Backend**: [FastAPI](https://fastapi.tiangolo.com)
- **Database**: [PostgreSQL](https://postgresql.org) 15 with [pgvector](https://github.com/pgvector/pgvector)
- **ORM**: [SQLAlchemy](https://sqlalchemy.org) 2.0
- **Migrations**: SQLAlchemy Core (with init scripts)
- **Container**: [Docker](https://docker.com) & [Docker Compose](https://docs.docker.com/compose)
- **Vector Operations**: pgvector extension for cosine similarity

## 📋 Prerequisites

Before you begin, ensure you have installed:
- [Docker](https://docs.docker.com/get-docker) (version 20.10+)
- [Docker Compose](https://docs.docker.com/compose/install) (version 2.0+)
- [Git](https://git-scm.com/downloads) (optional, for cloning)

## 🚀 Quick Start

### 1. Clone or Create Project

```bash
# Clone (if you have the repository)
git clone <your-repo-url>
cd fastapi-pgvector
```

```bash
# OR create new directory
mkdir fastapi-pgvector
cd fastapi-pgvector
```

### 2. Start with Docker
```bash
# Build and start containers
docker compose up --build -d

# Wait for database to initialize (about 10 seconds)
sleep 10

# Check if services are running
docker compose ps
```

### 3. Verify Installation
```bash
# Check API health
curl http://localhost:8000/health

# Should return: {"status":"ok"}
```

### 5. Access the API
API Root: http://localhost:8000

Interactive Docs: http://localhost:8000/docs

Alternative Docs: http://localhost:8000/redoc


📁 Project Structure
text
fastapi-pgvector/
├── app/                          # Application code
│   ├── __init__.py
│   ├── main.py                   # FastAPI application
│   ├── database.py                # Database connection
│   ├── models.py                  # SQLAlchemy models
│   └── schemas.py                 # Pydantic schemas
├── deployment/                    # Deployment files
│   └── init/
│       └── 01_schema.sql          # Initial schema with pgvector
├── docker-compose.yml             # Docker services configuration
├── Dockerfile                      # FastAPI container definition
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules
└── README.md                       # This file


### 📚 API Documentation
Endpoints
Method	Endpoint	Description
GET	    /	        Root endpoint with API info
GET	    /           health	Health check
POST	/           ingest	Add a new document
POST	/           search	Search similar documents




