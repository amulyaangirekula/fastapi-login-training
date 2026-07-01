import os
import json
from datetime import datetime, timedelta

from fastapi import FastAPI, Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from passlib.context import CryptContext
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT config
SECRET_KEY = os.getenv("SECRET_KEY", "replace-this-with-your-actual-secret-key")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

# OAuth2 setup
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Create JWT token
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# Verify JWT token
def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return {"error": "Invalid token"}

# Routes
@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html") as f:
        return f.read()

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    with open("users.json", "r") as f:
        data = json.load(f)

    for user in data["users"]:
        if user["username"] == form_data.username:
            if pwd_context.verify(form_data.password, user["password"]):
                token = create_access_token({"sub": user["username"]})
                return {
                    "access_token": token,
                    "token_type": "bearer"
                }
            else:
                return {"error": "Wrong password"}

    return {"error": "User not found"}

# Protected route
@app.get("/dashboard")
def dashboard(user=Depends(verify_token)):
    return {
        "message": "Welcome to dashboard!",
        "user": user
    }

@app.post("/signup")
def signup(username: str = Form(...), password: str = Form(...)):
    with open("users.json", "r") as f:
        data = json.load(f)

    hashed_password = pwd_context.hash(password)

    data["users"].append({
        "username": username,
        "password": hashed_password
    })

    with open("users.json", "w") as f:
        json.dump(data, f)

    return {"message": "User created"}