# FastAPI Login Training

This project is a small FastAPI authentication demo that shows how to build a simple login/signup flow with JWT-based authentication.

## What this project does

- Provides a basic frontend page for signup and login
- Stores user credentials in a JSON file
- Hashes passwords using bcrypt
- Issues and verifies JWT access tokens
- Protects a dashboard endpoint that requires a valid token

## Project structure

- main.py - FastAPI application with authentication routes
- index.html - Simple HTML frontend for interacting with the API
- users.json - JSON file used as a lightweight user store
- .gitignore - Files and folders that should not be committed

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- python-jose
- passlib
- bcrypt
- python-dotenv
- python-multipart

## Setup

1. Create and activate a virtual environment

   On Windows PowerShell:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies

   ```powershell
   pip install -r requirements.txt
   ```

3. Create your local environment file

   Create a file named .env in the project root and add your own values there.

   Example:

   ```env
   SECRET_KEY=replace-this-with-your-actual-secret-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

## Run the application

Start the FastAPI server:

```powershell
uvicorn main:app --reload
```

Open the app in your browser:

- http://127.0.0.1:8000/

## API endpoints

- GET / - Returns the simple frontend page
- POST /signup - Creates a new user account
- POST /login - Authenticates a user and returns a JWT token
- GET /dashboard - Protected route that requires a valid token

## Notes

- The app currently uses a JSON file for storage instead of a database.
- The JWT secret should never be committed to Git. Use a real secret value in your local .env file.
