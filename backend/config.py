import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"

VIDEOS_FILE = DATA_DIR / "videos.json"
CHANNELS_FILE = DATA_DIR / "channels.json"
HISTORY_FILE = DATA_DIR / "watch_history.json"

def get_data_dir() -> Path:
    DATA_DIR.mkdir(exist_ok=True)
    return DATA_DIR