from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import get_data_dir
from routes import videos, channels, history, stats, extract

get_data_dir()

app = FastAPI(title="BrainWeb API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(videos.router, prefix="/api", tags=["videos"])
app.include_router(channels.router, prefix="/api", tags=["channels"])
app.include_router(history.router, prefix="/api", tags=["history"])
app.include_router(stats.router, prefix="/api", tags=["stats"])
app.include_router(extract.router, prefix="/api", tags=["extract"])

@app.get("/")
def root():
    return {"message": "BrainWeb API v2.0", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}