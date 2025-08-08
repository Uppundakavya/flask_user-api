# Flask User Management REST API

## Description
This is a simple REST API built with Flask that allows managing user data in memory (no database).
The API supports CRUD operations (Create, Read, Update, Delete) for users.

## Features
- Create a new user (POST /users)
- Get all users (GET /users)
- Get a single user by ID (GET /users/<id>)
- Update a user (PUT /users/<id>)
- Delete a user (DELETE /users/<id>)

## Requirements
- Python 3.x
- Flask

## Installation
1. Install dependencies:
   ```bash
   pip install flask
   ```
2. Run the application:
   ```bash
   python app.py
   ```

## Testing with cURL
- Create user:
  ```bash
  curl -X POST -H "Content-Type: application/json" -d '{"id":"1","name":"John Doe","email":"john@example.com"}' http://127.0.0.1:5000/users
  ```
- Get all users:
  ```bash
  curl http://127.0.0.1:5000/users
  ```
