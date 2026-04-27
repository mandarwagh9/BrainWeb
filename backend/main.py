from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import get_data_dir

get_data_dir()

app = FastAPI(title="BrainWeb API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "BrainWeb API v2.0", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}