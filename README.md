# Project 2 REST API

## Overview

This project is a REST API built with **FastAPI** using **JWT Authentication**, **Role-Based Access Control (RBAC)**, **SQLAlchemy ORM**, and **SQLite/PostgreSQL**. It allows users to register, log in, create posts, comment on posts, and provides administrator-only features.

---

## Features

### Authentication

* User Registration
* User Login
* JWT Access Token
* Password Hashing using bcrypt
* Protected Routes

### Authorization

* User Role
* Admin Role
* Current User Dependency
* Role-Based Access Control (RBAC)

### Posts

* Create Post
* Get All Posts
* Get Single Post
* Update Own Post
* Delete Own Post

### Comments

* Create Comment
* Get Comments of a Post
* Update Own Comment
* Delete Own Comment

### Admin Features

* View All Users
* Delete Any User
* Delete Any Post
* Delete Any Comment

### Testing

* Pytest
* FastAPI TestClient
* Separate SQLite Test Database
* Dependency Override
* Authentication Tests
* Post Tests

---

## Project Structure

```text
project2_rest_api/
│
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   ├── posts.py
│   │   ├── comments.py
│   │   └── users.py
│   │
│   ├── services/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   ├── exception_handlers.py
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_posts.py
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd project2_rest_api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=sqlite:///./project.db
```

or

```env
DATABASE_URL=postgresql://username:password@localhost/database_name
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

## Running Tests

Run all tests:

```bash
python -m pytest
```

Run a specific test file:

```bash
python -m pytest tests/test_auth.py
```

```bash
python -m pytest tests/test_posts.py
```

---

## Technologies Used

* Python
* FastAPI
* SQLAlchemy
* SQLite / PostgreSQL
* Pydantic
* Passlib (bcrypt)
* Python-Jose (JWT)
* Pytest

---

## Author

Abdullah Qasim
