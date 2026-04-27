from fastapi import APIRouter
from storage import json_store

router = APIRouter()

@router.get("/channels")
def list_channels():
    return json_store.get_channels()

@router.get("/channels/{channel_id}")
def get_channel(channel_id: str):
    channels = json_store.get_channels()
    for channel in channels:
        if channel.get("id") == channel_id:
            return channel
    return {"error": "Channel not found"}, 404

@router.get("/channels/{channel_id}/videos")
def get_channel_videos(channel_id: str):
    videos = json_store.get_videos()
    channel_videos = [v for v in videos if v.get("channel_id") == channel_id]
    return channel_videos