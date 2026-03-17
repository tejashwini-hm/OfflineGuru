from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sqlite3

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str
    role: str


def get_db():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn


@router.post("/login")
def login(data: LoginRequest):
    db = get_db()

    try:
        user = db.execute(
            "SELECT * FROM users WHERE username=?",
            (data.username.strip(),)
        ).fetchone()

        # 🆕 create account
        if not user:
            db.execute(
                "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                (data.username.strip(), str(data.password).strip(), data.role.strip())
            )
            db.commit()

            return {
                "message": "Account created",
                "username": data.username,
                "role": data.role
            }

        # ❌ wrong password
        if str(user["password"]).strip() != str(data.password).strip():
            raise HTTPException(status_code=401, detail="Incorrect password")

        # ✅ success
        return {
            "message": "Login successful",
            "username": user["username"],
            "role": user["role"]
        }

    finally:
        db.close()