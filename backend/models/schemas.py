from pydantic import BaseModel
from typing import Optional

class VideoBase(BaseModel):
    id: str
    title: str
    url: str
    channel_id: str
    watched_at: str

class Video(VideoBase):
    duration: Optional[int] = None
    thumbnail: Optional[str] = None

class ChannelBase(BaseModel):
    id: str
    name: str
    url: str

class Channel(ChannelBase):
    video_count: int = 0
    total_watch_time: int = 0

class WatchHistoryEntry(BaseModel):
    id: str
    video_id: str
    watched_at: str
    completion_percentage: Optional[int] = None

class StatsOverview(BaseModel):
    total_videos: int
    total_channels: int
    total_watch_time_seconds: int

class TopChannel(BaseModel):
    channel_id: str
    channel_name: str
    video_count: int
    total_watch_time: int

class DailyStat(BaseModel):
    date: str
    video_count: int
    watch_time_seconds: int