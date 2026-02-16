Vision Engine – Face Grouping System

A modular Vision Engine that detects faces from images, groups similar faces automatically, and manages them using a PostgreSQL database with a Django REST API backend.

This project demonstrates real-world backend engineering practices including image processing, database design, and API integration.

📌 Project Overview

The Vision Engine processes uploaded images associated with a 16-digit UID, detects faces, groups similar faces together, and stores all metadata in a relational database. The system is designed to be scalable, maintainable, and production-ready.

🎯 Problem Statement

Multiple images are uploaded for a single person (identified by UID)

Each image may contain one or more faces

Faces must be:

Detected

Grouped by similarity

Stored efficiently

Safely deleted when required

🏗️ Architecture Overview
User / API
   ↓
Django REST API
   ↓
Vision Engine
   ├── Photo Scanner
   ├── Face Extractor
   ├── Face Grouping Logic
   └── Storage Layer
   ↓
PostgreSQL Database

🧠 Core Components
1️⃣ Vision Engine

Located in vision_engine/

Photo Scanner

Validates uploaded images

Filters unsupported or corrupted files

Marks jobs as safe for processing

Face Extractor

Detects faces using OpenCV

Crops and stores each detected face

Generates thumbnails for grouped faces

Face Grouping Logic

Converts face images into OpenCV-based embeddings

Uses Euclidean distance to measure similarity

Assigns faces to:

An existing group (if similar)

A new group (if no match found)

This approach is deterministic and easy to explain/debug.

2️⃣ Database Layer (PostgreSQL)

All persistence is handled using PostgreSQL.

Main Tables

persons – Stores UID-level identity

face_groups – Groups of similar faces per UID

faces – Individual detected face records

Each face record contains:

UID

Group ID

Image path

Similarity distance

Face embedding (stored as BYTEA)

All database operations are abstracted in:

vision_engine/db_postgres.py

3️⃣ Safe Deletion System

The system supports deletion at multiple levels:

Delete a single face

Delete an entire face group

Delete all data related to a UID

Deletion order:

Read file paths from database

Delete database records

Remove image files from disk

This guarantees data consistency and avoids orphaned files.

4️⃣ Django Backend & REST API

Backend built with Django

APIs implemented using Django REST Framework

PostgreSQL credentials managed using environment variables

The API layer acts as a bridge between:

External clients / frontend

Vision Engine logic

Database operations

🔐 Security & Best Practices

No hardcoded credentials (uses .env / environment variables)

Virtual environment (venv) for dependency isolation

Clear separation of concerns:

Vision processing

Database access

API layer

🚀 Why This Design Works Well

Modular and extensible architecture

Works reliably on Windows (no fragile C++ dependencies)

Database-driven face grouping (not in-memory)

Easy to upgrade to deep-learning embeddings later

Production-style Django + PostgreSQL integration

🧪 Limitations & Future Enhancements
Current Limitations

Uses OpenCV-based embeddings instead of deep-learning models

Planned Improvements

Integrate FaceNet / ArcFace embeddings

Add authentication & role-based permissions

Async processing using queues (Celery / Redis)

Dockerized deployment

The current architecture already supports these upgrades.

▶️ How to Run (High Level)
# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Start server
python manage.py runserver

🗣️ One-Line Description

A backend Vision Engine that detects and groups faces using OpenCV-based similarity, stores them in PostgreSQL, and exposes management APIs through Django REST Framework.

✅ Project Status

Face detection implemented

Grouping logic working

Database integrated

Safe deletion supported

Django backend running

Project completed successfully.