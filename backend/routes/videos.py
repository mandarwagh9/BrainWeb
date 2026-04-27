from fastapi import APIRouter, Query
from typing import Optional
from storage import json_store

router = APIRouter()

@router.get("/videos")
def list_videos(
    skip: int = 0,
    limit: int = 100,
    channel_id: Optional[str] = None
):
    videos = json_store.get_videos()
    if channel_id:
        videos = [v for v in videos if v.get("channel_id") == channel_id]
    return videos[skip:skip + limit]

@router.get("/videos/{video_id}")
def get_video(video_id: str):
    videos = json_store.get_videos()
    for video in videos:
        if video.get("id") == video_id:
            return video
    return {"error": "Video not found"}, 404

@router.get("/videos/search")
def search_videos(q: str = Query(..., min_length=1)):
    videos = json_store.get_videos()
    channels = json_store.get_channels()
    channel_map = {c["id"]: c["name"] for c in channels}
    q_lower = q.lower()
    results = []
    for video in videos:
        title = video.get("title", "").lower()
        channel_name = channel_map.get(video.get("channel_id", ""), "").lower()
        if q_lower in title or q_lower in channel_name:
            results.append(video)
    return results[:50]