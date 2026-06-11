from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

class RegisterModel(BaseModel):
    name: str
    email: str
    password: str
    role: str

class LoginModel(BaseModel):
    email: str
    password: str

@app.get("/")
def home():
    return {
        "message": "Doctor Patient API Running Successfully"
    }

@app.post("/register")
def register(user: RegisterModel):

    try:
        existing_user = (
            supabase.table("users")
            .select("*")
            .eq("email", user.email)
            .execute()
        )

        if existing_user.data:
            return {"success": False, "message": "Email already exists"}

        response = supabase.table("users").insert({
            "name": user.name,
            "email": user.email,
            "password": user.password,
            "role": user.role.lower()
        }).execute()

        return {"success": True, "data": response.data}

    except Exception as e:
        return {"success": False, "error": str(e)}
@app.post("/login")
def login(user: LoginModel):

    result = (
        supabase.table("users")
        .select("*")
        .eq("email", user.email)
        .eq("password", user.password)
        .execute()
    )

    if result.data:
        return {
            "success": True,
            "message": "Login Successful",
            "role": result.data[0]["role"]
        }

    return {
        "success": False,
        "message": "Invalid Email or Password"
    }

@app.post("/logout")
def logout():
    return {
        "success": True,
        "message": "Logout Successful"
    }