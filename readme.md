# Task Management Application

A responsive full-stack task management web application built with Flask.

The application allows users to securely create, manage, track, and organize their tasks through a web interface and REST API.

## Features

- User registration
- User login and logout
- Secure password hashing
- Authentication and authorization
- Create tasks
- View tasks
- Update tasks
- Delete tasks
- Mark tasks as completed
- Task priorities
- Task due dates
- Search tasks
- Filter by status
- Filter by priority
- Dashboard statistics
- RESTful API
- Responsive design
- User-specific task access

## Technology Stack

### Backend

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Database

- SQLite

### API

- REST
- JSON

## Project Structure

```text
task-manager/
│
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   └── task.py
│
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py
│   ├── task_routes.py
│   └── api_routes.py
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── add_task.html
│   ├── edit_task.html
│   └── 404.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── app.js