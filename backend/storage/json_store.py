import json
from typing import List
from pathlib import Path
from config import VIDEOS_FILE, CHANNELS_FILE, HISTORY_FILE

def _load_json(file_path: Path) -> List[dict]:
    if not file_path.exists():
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def _save_json(file_path: Path, data: List[dict]) -> None:
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def get_videos() -> List[dict]:
    return _load_json(VIDEOS_FILE)

def save_videos(videos: List[dict]) -> None:
    _save_json(VIDEOS_FILE, videos)

def get_channels() -> List[dict]:
    return _load_json(CHANNELS_FILE)

def save_channels(channels: List[dict]) -> None:
    _save_json(CHANNELS_FILE, channels)

def get_history() -> List[dict]:
    return _load_json(HISTORY_FILE)

def save_history(history: List[dict]) -> None:
    _save_json(HISTORY_FILE, history)