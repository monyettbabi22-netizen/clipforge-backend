from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="CLIPFORGE AI ENGINE")

# ==========================
# CORS
# ==========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://clipforge-frontend-ten.vercel.app",
        "http://localhost:3000",
        "http://localhost:3005",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================
# HOME
# ==========================

@app.get("/")
def home():
    return {
        "status": "online",
        "engine": "CLIPFORGE AI"
    }

# ==========================
# PROCESS VIDEO
# ==========================

@app.post("/process")
async def process(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)

    path = os.path.join("uploads", file.filename)

    with open(path, "wb") as f:
        f.write(await file.read())

    # TODO:
    # 1. Whisper transcription
    # 2. AI highlight detection
    # 3. FFmpeg cutting
    # 4. Subtitle rendering
    # 5. Export Shorts

    return {
        "success": True,
        "message": "Video diterima AI Engine. Processing queue aktif.",
        "file": file.filename,
        "path": path
    }
