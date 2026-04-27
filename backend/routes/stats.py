from fastapi import APIRouter
from collections import defaultdict
from storage import json_store
from models.schemas import StatsOverview, TopChannel, DailyStat

router = APIRouter()

@router.get("/stats/overview", response_model=StatsOverview)
def get_overview():
    videos = json_store.get_videos()
    channels = json_store.get_channels()
    total_watch_time = sum(v.get("duration", 0) for v in videos)
    return StatsOverview(
        total_videos=len(videos),
        total_channels=len(channels),
        total_watch_time_seconds=total_watch_time
    )

@router.get("/stats/top-channels")
def get_top_channels(limit: int = 10):
    channels = json_store.get_channels()
    videos = json_store.get_videos()
    channel_watch_time = defaultdict(int)
    channel_video_count = defaultdict(int)
    for video in videos:
        ch_id = video.get("channel_id")
        if ch_id:
            channel_watch_time[ch_id] += video.get("duration", 0)
            channel_video_count[ch_id] += 1
    channel_map = {c["id"]: c["name"] for c in channels}
    top_channels = []
    for ch_id, watch_time in channel_watch_time.items():
        top_channels.append(TopChannel(
            channel_id=ch_id,
            channel_name=channel_map.get(ch_id, "Unknown"),
            video_count=channel_video_count[ch_id],
            total_watch_time=watch_time
        ))
    top_channels.sort(key=lambda x: x.total_watch_time, reverse=True)
    return top_channels[:limit]

@router.get("/stats/daily")
def get_daily_stats():
    videos = json_store.get_videos()
    daily = defaultdict(lambda: {"video_count": 0, "watch_time_seconds": 0})
    for video in videos:
        date = video.get("watched_at", "")[:10]
        if date:
            daily[date]["video_count"] += 1
            daily[date]["watch_time_seconds"] += video.get("duration", 0)
    result = []
    for date, stats in sorted(daily.items()):
        result.append(DailyStat(
            date=date,
            video_count=stats["video_count"],
            watch_time_seconds=stats["watch_time_seconds"]
        ))
    return result