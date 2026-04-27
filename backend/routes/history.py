from fastapi import APIRouter, Query
from typing import Optional
from storage import json_store

router = APIRouter()

@router.get("/history")
def get_history(
    skip: int = 0,
    limit: int = 100,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
):
    history = json_store.get_history()
    if start_date:
        history = [h for h in history if h.get("watched_at", "") >= start_date]
    if end_date:
        history = [h for h in history if h.get("watched_at", "") <= end_date]
    return history[skip:skip + limit]

@router.get("/history/timeline")
def get_timeline():
    history = json_store.get_history()
    timeline = {}
    for entry in history:
        date = entry.get("watched_at", "")[:10]
        if date:
            timeline[date] = timeline.get(date, 0) + 1
    return timeline