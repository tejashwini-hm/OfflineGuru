from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# ✅ import routers
from auth import router as auth_router
from lessons import router as lesson_router
from quiz import router as quiz_router

# ✅ CREATE APP FIRST
app = FastAPI()

# ✅ CORS (frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Home route
@app.get("/")
def home():
    return {"message": "OfflineGuru backend running"}

# ✅ include routers (REAL APIs)
app.include_router(auth_router)
app.include_router(lesson_router)
app.include_router(quiz_router)

# ✅ serve uploaded files (MUST BE LAST)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")