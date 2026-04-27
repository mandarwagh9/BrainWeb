import json
import re
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs
from storage import json_store

def get_video_id_from_url(url):
    if not url:
        return None
    try:
        parsed_url = urlparse(url)
        if "youtube.com" in parsed_url.hostname:
            if parsed_url.path == "/watch":
                return parse_qs(parsed_url.query).get("v", [None])[0]
            if parsed_url.path.startswith("/shorts/"):
                return parsed_url.path.split("/shorts/")[1].split("?")[0]
        elif "youtu.be" in parsed_url.hostname:
            return parsed_url.path[1:].split("?")[0]
    except Exception:
        pass
    return None

def get_safe_id(text, prefix=""):
    if not text or not isinstance(text, str):
        import random
        return f"{prefix}unknown-{random.randint(10000,99999)}"
    safe = "".join(c for c in text if c.isalnum() or c in "-_").strip()[:60]
    return f"{prefix}{safe.lower()}" if safe else f"{prefix}unknown"

def extract_youtube_history(html_filepath):
    extracted_videos = []
    extracted_channels = []
    channel_map = {}

    try:
        with open(html_filepath, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print(f"File not found: {html_filepath}")
        return None

    soup = BeautifulSoup(html_content, 'html.parser')
    video_entries = soup.select('div.content-cell')
    if not video_entries:
        video_entries = soup.select('div.outer-cell')

    print(f"Found {len(video_entries)} video entries")

    for idx, entry in enumerate(video_entries):
        video_link = entry.find('a', href=re.compile(r"youtube\.com/watch\?v="))
        if not video_link:
            continue

        video_url = video_link.get('href', '')
        video_id = get_video_id_from_url(video_url)
        if not video_id:
            continue

        title = video_link.get_text(strip=True).replace("Watched ", "")

        channel_name = "Unknown Channel"
        channel_link = entry.find('a', href=re.compile(r"youtube\.com/(channel/|@|c/)"))
        if channel_link:
            channel_name = channel_link.get_text(strip=True)

        channel_id = get_safe_id(channel_name, "channel-")
        if channel_id not in channel_map:
            channel_map[channel_id] = {
                "id": channel_id,
                "name": channel_name,
                "url": f"https://www.youtube.com/channel/{channel_id.replace('channel-', '')}",
                "video_count": 0,
                "total_watch_time": 0
            }
            extracted_channels.append(channel_map[channel_id])

        timestamp_text = "N/A"
        entry_text = entry.get_text(separator=" ", strip=True)
        time_patterns = [
            r"\b\w{3}\s\d{1,2},\s\d{4},\s\d{1,2}:\d{2}:\d{2}\s[AP]M\s[A-Z]{2,4}\b",
            r"\b\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}",
        ]
        for pattern in time_patterns:
            match = re.search(pattern, entry_text)
            if match:
                timestamp_text = match.group(0)
                break

        video_data = {
            "id": get_safe_id(video_id, "video-"),
            "title": title,
            "url": video_url,
            "channel_id": channel_id,
            "watched_at": timestamp_text,
            "duration": 0,
            "thumbnail": f"https://img.youtube.com/vi/{video_id}/mqdefault.jpg"
        }
        extracted_videos.append(video_data)
        channel_map[channel_id]["video_count"] += 1

    json_store.save_videos(extracted_videos)
    json_store.save_channels(extracted_channels)

    print(f"Extracted {len(extracted_videos)} videos and {len(extracted_channels)} channels")
    return {"videos": extracted_videos, "channels": extracted_channels}