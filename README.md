# Django Task Management API

## Project Description
A Task Management REST API built using Django
and Django REST Framework.

## Features
- User Registration
- User Login
- JWT Authentication
- Create Tasks
- Update Tasks
- Delete Tasks
- View Tasks

## Technologies Used
- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT
- Postman

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install requirements:

pip install -r requirements.txt

4. Run migrations:

python manage.py migrate

5. Start server:

python manage.py runserver

## API Endpoint Reference

| Method | Endpoint | Function |
|---|---|---|
| POST | `/api/register/` | Register user |
| POST | `/api/token/` | User login |
| POST | `/api/token/refresh/` | Refresh JWT |
| GET | `/api/tasks/` | View all tasks |
| POST | `/api/tasks/` | Create task |
| GET | `/api/tasks/{id}/` | View specific task |
| PUT | `/api/tasks/{id}/` | Update task |
| PATCH | `/api/tasks/{id}/` | Partial update |
| DELETE | `/api/tasks/{id}/` | Delete task |

## Authentication

This API uses JWT authentication.

For protected endpoints, add this request header:

"Authorization: Bearer <access_token>"

## Testing

All API endpoints are tested using Postman.

