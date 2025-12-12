Django CRUD REST API – Technical Challenge
Overview

This project implements a production-ready Django REST API designed to:

Retrieve data from an external API

Persist the data into a PostgreSQL database

Expose a full CRUD RESTful interface

Operate in a cloud environment using Docker

The solution follows clean architecture principles and is structured to be scalable, maintainable, and suitable for production deployment.

Tech Stack

Python 3.12

Django

Django REST Framework

PostgreSQL (Render Cloud)

Docker

Gunicorn

Requests

External Data Source

The application consumes data from the Rick and Morty API:

https://rickandmortyapi.com/api/character


The API provides paginated character data, which is ingested and stored locally.

Project Architecture
.
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   └── characters/
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       ├── urls.py
│       ├── services/
│       │   └── rick_and_morty_client.py
│       └── management/
│           └── commands/
│               └── sync_characters.py
├── manage.py
├── Dockerfile
└── requirements.txt

Architectural Highlights

Service layer for external API consumption

Management command for data ingestion

Upsert strategy to prevent duplicate records

Separation of concerns between API, business logic, and infrastructure

Data Model

The core domain entity is Character, which mirrors the external API structure while remaining independent of it.

Key fields include:

external_id (unique identifier from the external API)

name

status

species

type

gender

origin_name

location_name

image

Data Ingestion

A custom Django management command is provided to synchronize data from the external API:

python manage.py sync_characters

Ingestion Process

Fetches paginated data from the external API

Normalizes the data into internal models

Performs bulk upserts into PostgreSQL

Ensures idempotency using a unique external_id

This command can be safely re-run without creating duplicates.

REST API Endpoints

The API exposes a full CRUD interface:

Method	Endpoint	Description
GET	/api/v1/characters/	List all characters
GET	/api/v1/characters/{id}/	Retrieve character detail
POST	/api/v1/characters/	Create a new character
PUT	/api/v1/characters/{id}/	Update a character
PATCH	/api/v1/characters/{id}/	Partial update
DELETE	/api/v1/characters/{id}/	Delete a character
Features

Pagination

Validation via serializers

Clean JSON responses

Ready for frontend consumption

Database

PostgreSQL

Hosted on Render Cloud

Connected via DATABASE_URL environment variable

Migrations managed by Django

Docker & Deployment

The application is fully dockerized and ready for deployment on Render.

Build and Run Locally
docker build -t django-crud-api .
docker run -p 8000:8000 -e PORT=8000 django-crud-api

Runtime Behavior

Applies migrations automatically

Runs the application using Gunicorn

Configured via environment variables:

DATABASE_URL

SECRET_KEY

DEBUG

ALLOWED_HOSTS

Environment Variables
Variable	Description
DATABASE_URL	PostgreSQL connection string
SECRET_KEY	Django secret key
DEBUG	Debug mode (False in production)
ALLOWED_HOSTS	Allowed hosts for deployment
Best Practices Applied

Clean project structure

Idempotent data ingestion

Efficient bulk database operations

Environment-based configuration

Production-ready Docker setup

Separation of concerns

Conclusion

This project demonstrates a complete backend solution that covers:

External data ingestion

Database persistence

RESTful API design

Cloud deployment readiness

The architecture is intentionally simple but extensible, and suitable for real-world production scenarios.

If you require a deeper explanation of any part of the system (architecture, data ingestion strategy, or deployment process), feel free to reach out.

Author:
Sergio Martinez
Senior Full-Stack Developer