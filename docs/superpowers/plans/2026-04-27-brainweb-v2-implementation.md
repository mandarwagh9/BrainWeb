# BrainWeb 2.0 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a complete rewrite of BrainWeb with separate frontend/backend architecture, featuring graph visualization, timeline view, statistics dashboard, and search functionality.

**Architecture:** Vite + Vanilla JS frontend talks to FastAPI backend, both using JSON file storage. Frontend is SPA with client-side routing between views.

**Tech Stack:** FastAPI, Python 3.8+, Vite, Vanilla JS, D3.js v7, Pydantic

---

## File Structure

```
brainweb-v2/
├── backend/
│   ├── main.py                    # FastAPI app entry point
│   ├── config.py                  # Configuration settings
│   ├── requirements.txt           # Python dependencies
│   ├── extractor.py               # YouTube history HTML parser
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py             # Pydantic models
│   ├── storage/
│   │   ├── __init__.py
│   │   └── json_store.py         # JSON file CRUD operations
│   └── routes/
│       ├── __init__.py
│       ├── videos.py             # /api/videos endpoints
│       ├── channels.py           # /api/channels endpoints
│       ├── history.py            # /api/history endpoints
│       ├── stats.py              # /api/stats endpoints
│       └── extract.py            # /api/extract endpoint
├── frontend/
│   ├── index.html                # Main HTML shell
│   ├── package.json
│   ├── vite.config.js
│   ├── .gitignore
│   └── src/
│       ├── main.js               # App init + router
│       ├── api.js                # API client
│       ├── utils.js              # Utilities
│       ├── views/
│       │   ├── graph.js          # Graph visualization view
│       │   ├── timeline.js       # Timeline view
│       │   ├── dashboard.js      # Stats dashboard view
│       │   └── search.js         # Search view
│       └── styles/
│           └── main.css          # All styles
├── data/
│   ├── .gitkeep
│   └── sample_data.json          # Sample data for testing
└── README.md
```

---

### Task 1: Backend Setup - FastAPI Project Structure

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/config.py`
- Create: `backend/main.py`
- Create: `backend/models/__init__.py`
- Create: `backend/models/schemas.py`
- Create: `backend/storage/__init__.py`
- Create: `backend/storage/json_store.py`
- Create: `backend/routes/__init__.py`

- [ ] **Step 1: Create backend/requirements.txt**

```text
fastapi==0.109.0
uvicorn==0.27.0
pydantic==2.5.3
python-multipart==0.0.6
beautifulsoup4==4.12.3
lxml==5.1.0
```

- [ ] **Step 2: Run pip install in backend folder**

Run: `pip install -r backend/requirements.txt`
Expected: Packages installed successfully

- [ ] **Step 3: Create backend/config.py**

```python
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
```

- [ ] **Step 4: Create backend/models/schemas.py**

```python
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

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
```

- [ ] **Step 5: Create backend/storage/json_store.py**

```python
import json
from typing import List, Optional, Any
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
```

- [ ] **Step 6: Create backend/main.py**

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import videos, channels, history, stats, extract
from config import get_data_dir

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
```

- [ ] **Step 7: Run backend to verify it starts**

Run: `cd brainweb-v2/backend; uvicorn main:app --port 8000`
Expected: Server starts on port 8000
Stop with Ctrl+C

- [ ] **Step 8: Commit**

```bash
cd brainweb-v2
git add backend/requirements.txt backend/config.py backend/main.py backend/models/ backend/storage/ backend/routes/
git commit -m "feat: add FastAPI backend setup with JSON storage"
```

---

### Task 2: Backend Routes - API Endpoints

**Files:**
- Create: `backend/routes/videos.py`
- Create: `backend/routes/channels.py`
- Create: `backend/routes/history.py`
- Create: `backend/routes/stats.py`
- Create: `backend/routes/extract.py`

- [ ] **Step 1: Create backend/routes/videos.py**

```python
from fastapi import APIRouter, Query
from typing import Optional
from storage import json_store
from models.schemas import Video

router = APIRouter()

@router.get("/videos", response_model=list[Video])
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

    results = []
    q_lower = q.lower()
    for video in videos:
        title = video.get("title", "").lower()
        channel_name = channel_map.get(video.get("channel_id", ""), "").lower()
        if q_lower in title or q_lower in channel_name:
            results.append(video)
    return results[:50]
```

- [ ] **Step 2: Create backend/routes/channels.py**

```python
from fastapi import APIRouter
from storage import json_store
from models.schemas import Channel

router = APIRouter()

@router.get("/channels", response_model=list[Channel])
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
```

- [ ] **Step 3: Create backend/routes/history.py**

```python
from fastapi import APIRouter, Query
from typing import Optional
from datetime import datetime
from storage import json_store
from models.schemas import WatchHistoryEntry

router = APIRouter()

@router.get("/history", response_model=list[WatchHistoryEntry])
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
```

- [ ] **Step 4: Create backend/routes/stats.py**

```python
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
```

- [ ] **Step 5: Create backend/routes/extract.py**

```python
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import tempfile
import os
from extractor import extract_youtube_history

router = APIRouter()

@router.post("/extract")
async def extract_history(file: UploadFile = File(...)):
    if not file.filename.endswith(".html"):
        raise HTTPException(status_code=400, detail="Only HTML files accepted")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        result = extract_youtube_history(tmp_path)
        os.unlink(tmp_path)

        if result:
            return {"status": "success", "message": f"Extracted {len(result)} items"}
        else:
            raise HTTPException(status_code=500, detail="Extraction failed")
    except Exception as e:
        os.unlink(tmp_path)
        raise HTTPException(status_code=500, detail=str(e))
```

- [ ] **Step 6: Run backend and test endpoints**

Run: `cd brainweb-v2/backend; uvicorn main:app --port 8000 --reload`
In another terminal test: `curl http://localhost:8000/health`
Expected: {"status":"healthy"}

- [ ] **Step 7: Commit**

```bash
cd brainweb-v2
git add backend/routes/
git commit -m "feat: add all API routes for videos, channels, history, stats, extract"
```

---

### Task 3: Backend - HTML Extractor

**Files:**
- Modify: `backend/extractor.py`

- [ ] **Step 1: Create backend/extractor.py**

```python
import json
import re
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs
from pathlib import Path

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
        return f"{prefix}unknown-{id(text)}"
    import random
    import string
    safe = "".join(c for c in text if c.isalnum() or c in "-_").strip()
    if not safe:
        return f"{prefix}empty-{''.join(random.choices(string.ascii_lowercase, k=5))}"
    return f"{prefix}{safe[:60].lower()}"

def extract_youtube_history(html_filepath):
    extracted_videos = []
    extracted_channels = []

    try:
        with open(html_filepath, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print(f"File not found: {html_filepath}")
        return None

    soup = BeautifulSoup(html_content, 'html.parser')

    video_entries = soup.select('div.content-cell')
    if not video_entries:
        print("No video entries found. Trying alternative selectors...")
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

        timestamp_text = "N/A"
        entry_text = entry.get_text(separator=" ", strip=True)
        time_patterns = [
            r"\b\w{3}\s\d{1,2},\s\d{4},\s\d{1,2}:\d{2}:\d{2}\s[AP]M\s[A-Z]{2,4}\b",
            r"\b\d{1,2}\s\w{3}\s\d{4},\s\d{1,2}:\d{2}:\d{2}\s[A-Z]{2,4}\b",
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

        existing_channel = next((c for c in extracted_channels if c["id"] == channel_id), None)
        if not existing_channel:
            channel_data = {
                "id": channel_id,
                "name": channel_name,
                "url": f"https://www.youtube.com/channel/{channel_id.replace('channel-', '')}",
                "video_count": 0,
                "total_watch_time": 0
            }
            extracted_channels.append(channel_data)

    print(f"Extracted {len(extracted_videos)} videos and {len(extracted_channels)} channels")
    return {"videos": extracted_videos, "channels": extracted_channels}
```

- [ ] **Step 2: Test the extractor**

Create a test script to verify it works with sample HTML

- [ ] **Step 3: Commit**

```bash
cd brainweb-v2
git add backend/extractor.py
git commit -m "feat: add YouTube history HTML extractor"
```

---

### Task 4: Frontend Setup - Vite + Vanilla JS

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/vite.config.js`
- Create: `frontend/.gitignore`
- Create: `frontend/index.html`

- [ ] **Step 1: Create frontend/package.json**

```json
{
  "name": "brainweb-frontend",
  "version": "2.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "d3": "^7.8.5"
  },
  "devDependencies": {
    "vite": "^5.0.0"
  }
}
```

- [ ] **Step 2: Create frontend/vite.config.js**

```javascript
import { defineConfig } from 'vite'

export default defineConfig({
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  },
  build: {
    outDir: 'dist'
  }
})
```

- [ ] **Step 3: Create frontend/.gitignore**

```
node_modules/
dist/
.DS_Store
```

- [ ] **Step 4: Create frontend/index.html**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>BrainWeb 2.0</title>
  <link rel="stylesheet" href="/src/styles/main.css">
</head>
<body>
  <div id="app">
    <nav class="sidebar">
      <div class="logo">
        <h1>🧠 BrainWeb</h1>
      </div>
      <ul class="nav-links">
        <li><a href="#graph" class="nav-link active" data-view="graph">Graph</a></li>
        <li><a href="#timeline" class="nav-link" data-view="timeline">Timeline</a></li>
        <li><a href="#dashboard" class="nav-link" data-view="dashboard">Dashboard</a></li>
        <li><a href="#search" class="nav-link" data-view="search">Search</a></li>
      </ul>
      <div class="upload-section">
        <input type="file" id="fileInput" accept=".html" style="display: none;">
        <button id="uploadBtn" class="btn-primary">Upload History</button>
      </div>
    </nav>
    <main class="content">
      <div id="view-graph" class="view active">
        <h2>Knowledge Graph</h2>
        <div id="graph-container"></div>
      </div>
      <div id="view-timeline" class="view">
        <h2>Timeline</h2>
        <div id="timeline-container"></div>
      </div>
      <div id="view-dashboard" class="view">
        <h2>Statistics Dashboard</h2>
        <div id="dashboard-container"></div>
      </div>
      <div id="view-search" class="view">
        <h2>Search</h2>
        <div class="search-box">
          <input type="text" id="searchInput" placeholder="Search videos and channels...">
        </div>
        <div id="search-results"></div>
      </div>
    </main>
  </div>
  <div id="tooltip" class="tooltip"></div>
  <script type="module" src="/src/main.js"></script>
</body>
</html>
```

- [ ] **Step 5: Install frontend dependencies**

Run: `cd brainweb-v2/frontend; npm install`
Expected: Dependencies installed

- [ ] **Step 6: Run dev server and verify**

Run: `cd brainweb-v2/frontend; npm run dev`
Expected: Vite starts on port 3000
Stop with Ctrl+C

- [ ] **Step 7: Commit**

```bash
cd brainweb-v2
git add frontend/package.json frontend/vite.config.js frontend/.gitignore frontend/index.html
git commit -m "feat: add frontend Vite setup with SPA structure"
```

---

### Task 5: Frontend - Main App + API Client

**Files:**
- Create: `frontend/src/main.js`
- Create: `frontend/src/api.js`
- Create: `frontend/src/utils.js`

- [ ] **Step 1: Create frontend/src/api.js**

```javascript
const API_BASE = '/api';

async function fetchJSON(url, options = {}) {
  const response = await fetch(`${API_BASE}${url}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers
    }
  });
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }
  return response.json();
}

export const api = {
  videos: {
    list: (skip = 0, limit = 100, channelId = null) => {
      let url = `/videos?skip=${skip}&limit=${limit}`;
      if (channelId) url += `&channel_id=${channelId}`;
      return fetchJSON(url);
    },
    get: (id) => fetchJSON(`/videos/${id}`),
    search: (q) => fetchJSON(`/videos/search?q=${encodeURIComponent(q)}`)
  },
  channels: {
    list: () => fetchJSON('/channels'),
    get: (id) => fetchJSON(`/channels/${id}`),
    videos: (id) => fetchJSON(`/channels/${id}/videos`)
  },
  history: {
    list: (skip = 0, limit = 100, startDate = null, endDate = null) => {
      let url = `/history?skip=${skip}&limit=${limit}`;
      if (startDate) url += `&start_date=${startDate}`;
      if (endDate) url += `&end_date=${endDate}`;
      return fetchJSON(url);
    },
    timeline: () => fetchJSON('/history/timeline')
  },
  stats: {
    overview: () => fetchJSON('/stats/overview'),
    topChannels: (limit = 10) => fetchJSON(`/stats/top-channels?limit=${limit}`),
    daily: () => fetchJSON('/stats/daily')
  },
  extract: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await fetch(`${API_BASE}/extract`, {
      method: 'POST',
      body: formData
    });
    if (!response.ok) throw new Error('Extraction failed');
    return response.json();
  }
};
```

- [ ] **Step 2: Create frontend/src/utils.js**

```javascript
export function formatDuration(seconds) {
  if (!seconds || seconds === 0) return '0s';
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const secs = seconds % 60;
  if (hours > 0) return `${hours}h ${minutes}m`;
  if (minutes > 0) return `${minutes}m ${secs}s`;
  return `${secs}s`;
}

export function formatDate(dateStr) {
  if (!dateStr || dateStr === 'N/A') return 'Unknown';
  try {
    const date = new Date(dateStr);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  } catch {
    return dateStr;
  }
}

export function debounce(fn, delay) {
  let timeout;
  return (...args) => {
    clearTimeout(timeout);
    timeout = setTimeout(() => fn(...args), delay);
  };
}

export function getSafeId(text, prefix = '') {
  if (!text || typeof text !== 'string') {
    return `${prefix}unknown-${Math.random().toString(36).substring(2, 7)}`;
  }
  let id = text.trim().replace(/[^\w\s-]/g, '').replace(/\s+/g, '-').toLowerCase();
  if (id.length > 60) id = id.substring(0, 60);
  if (!id) return `${prefix}empty-${Math.random().toString(36).substring(2, 7)}`;
  return `${prefix}${id}`;
}
```

- [ ] **Step 3: Create frontend/src/main.js**

```javascript
import { api } from './api.js';
import { initGraphView } from './views/graph.js';
import { initTimelineView } from './views/timeline.js';
import { initDashboardView } from './views/dashboard.js';
import { initSearchView } from './views/search.js';

const views = {
  graph: initGraphView,
  timeline: initTimelineView,
  dashboard: initDashboardView,
  search: initSearchView
};

function navigate(viewName) {
  document.querySelectorAll('.view').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('.nav-link').forEach(el => el.classList.remove('active'));

  const viewEl = document.getElementById(`view-${viewName}`);
  const navLink = document.querySelector(`.nav-link[data-view="${viewName}"]`);

  if (viewEl) viewEl.classList.add('active');
  if (navLink) navLink.classList.add('active');

  const initFn = views[viewName];
  if (initFn) initFn();
}

function initRouter() {
  const hash = window.location.hash.slice(1) || 'graph';
  navigate(hash);

  window.addEventListener('hashchange', () => {
    const viewName = window.location.hash.slice(1) || 'graph';
    navigate(viewName);
  });
}

function initNavigation() {
  document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      const view = link.dataset.view;
      window.location.hash = view;
    });
  });
}

function initUpload() {
  const fileInput = document.getElementById('fileInput');
  const uploadBtn = document.getElementById('uploadBtn');

  uploadBtn.addEventListener('click', () => fileInput.click());

  fileInput.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    try {
      uploadBtn.textContent = 'Processing...';
      await api.extract(file);
      uploadBtn.textContent = 'Uploaded!';
      setTimeout(() => {
        uploadBtn.textContent = 'Upload History';
        navigate('graph');
      }, 1500);
    } catch (err) {
      alert('Upload failed: ' + err.message);
      uploadBtn.textContent = 'Upload History';
    }
  });
}

document.addEventListener('DOMContentLoaded', () => {
  initRouter();
  initNavigation();
  initUpload();
});
```

- [ ] **Step 4: Commit**

```bash
cd brainweb-v2
git add frontend/src/main.js frontend/src/api.js frontend/src/utils.js
git commit -m "feat: add main app with router and API client"
```

---

### Task 6: Frontend - CSS Styles

**Files:**
- Create: `frontend/src/styles/main.css`

- [ ] **Step 1: Create frontend/src/styles/main.css**

```css
:root {
  --bg-primary: #121212;
  --bg-secondary: #1e1e1e;
  --bg-tertiary: #2a2a2a;
  --text-primary: #ffffff;
  --text-secondary: #b0b0b0;
  --accent: #00bcd4;
  --accent-hover: #00acc1;
  --secondary: #7c4dff;
  --border: #333;
  --shadow: rgba(0, 0, 0, 0.3);
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: var(--bg-primary);
  color: var(--text-primary);
  overflow: hidden;
}

#app {
  display: flex;
  height: 100vh;
}

.sidebar {
  width: 220px;
  background: var(--bg-secondary);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 20px;
}

.logo h1 {
  font-size: 20px;
  color: var(--accent);
  margin-bottom: 30px;
}

.nav-links {
  list-style: none;
  flex: 1;
}

.nav-links li {
  margin-bottom: 8px;
}

.nav-link {
  display: block;
  padding: 12px 16px;
  color: var(--text-secondary);
  text-decoration: none;
  border-radius: 8px;
  transition: all 0.2s;
}

.nav-link:hover {
  background: var(--bg-tertiary);
  color: var(--text-primary);
}

.nav-link.active {
  background: var(--accent);
  color: var(--bg-primary);
  font-weight: 600;
}

.upload-section {
  margin-top: auto;
  padding-top: 20px;
}

.btn-primary {
  width: 100%;
  padding: 12px;
  background: var(--accent);
  color: var(--bg-primary);
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: background 0.2s;
}

.btn-primary:hover {
  background: var(--accent-hover);
}

.content {
  flex: 1;
  overflow: hidden;
  position: relative;
}

.view {
  display: none;
  height: 100%;
  overflow: auto;
  padding: 30px;
}

.view.active {
  display: block;
}

.view h2 {
  margin-bottom: 20px;
  font-weight: 500;
}

#graph-container,
#timeline-container,
#dashboard-container,
#search-results {
  height: calc(100% - 60px);
}

/* Graph View */
#graph-container svg {
  width: 100%;
  height: 100%;
}

.node circle {
  stroke: #fff;
  stroke-width: 1.5px;
  cursor: pointer;
}

.node text {
  fill: #eee;
  font-size: 10px;
  pointer-events: none;
  text-anchor: middle;
}

.link {
  stroke: #555;
  stroke-opacity: 0.5;
  stroke-width: 1.5px;
}

/* Timeline */
.timeline-grid {
  display: grid;
  grid-template-columns: repeat(52, 1fr);
  gap: 2px;
  margin-top: 20px;
}

.timeline-day {
  width: 12px;
  height: 12px;
  border-radius: 2px;
  background: var(--bg-tertiary);
}

.timeline-day.level-1 { background: #0d5148; }
.timeline-day.level-2 { background: #168a7a; }
.timeline-day.level-3 { background: #00bcd4; }
.timeline-day.level-4 { background: #00e5ff; }

/* Dashboard */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background: var(--bg-secondary);
  padding: 20px;
  border-radius: 12px;
  border: 1px solid var(--border);
}

.stat-card h3 {
  font-size: 14px;
  color: var(--text-secondary);
  margin-bottom: 8px;
}

.stat-card .value {
  font-size: 28px;
  font-weight: 600;
  color: var(--accent);
}

/* Search */
.search-box {
  margin-bottom: 20px;
}

.search-box input {
  width: 100%;
  max-width: 500px;
  padding: 12px 16px;
  font-size: 16px;
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  border-radius: 8px;
  color: var(--text-primary);
}

.search-box input:focus {
  outline: none;
  border-color: var(--accent);
}

.search-result {
  background: var(--bg-secondary);
  padding: 16px;
  border-radius: 8px;
  margin-bottom: 10px;
  border: 1px solid var(--border);
}

.search-result h4 {
  margin-bottom: 8px;
  color: var(--accent);
}

.search-result p {
  color: var(--text-secondary);
  font-size: 14px;
}

/* Tooltip */
.tooltip {
  position: absolute;
  padding: 10px;
  background: rgba(0, 0, 0, 0.9);
  color: #fff;
  border-radius: 5px;
  font-size: 13px;
  max-width: 300px;
  opacity: 0;
  pointer-events: none;
  z-index: 1000;
  box-shadow: 0 2px 8px var(--shadow);
}

/* Responsive */
@media (max-width: 768px) {
  .sidebar {
    width: 60px;
    padding: 10px;
  }

  .logo h1 {
    display: none;
  }

  .nav-link {
    padding: 10px;
    text-align: center;
  }

  .nav-link::before {
    content: attr(data-view);
    font-size: 10px;
  }

  .upload-section .btn-primary::before {
    content: '↑';
    font-size: 20px;
  }

  .btn-primary {
    padding: 10px;
  }
}
```

- [ ] **Step 2: Commit**

```bash
cd brainweb-v2
git add frontend/src/styles/main.css
git commit -m "feat: add dark theme styles with responsive layout"
```

---

### Task 7: Frontend - Graph View (D3.js)

**Files:**
- Create: `frontend/src/views/graph.js`

- [ ] **Step 1: Create frontend/src/views/graph.js**

```javascript
import * as d3 from 'd3';
import { api } from '../api.js';

let nodes = [];
let links = [];
let simulation;
let svg, g, tooltip;
let linkElements, nodeElements;

function getNodeRadius(group) {
  const radii = {
    internet: 35,
    website: 25,
    channel: 18,
    video: 10
  };
  return radii[group] || 12;
}

function getSafeId(text, prefix = "") {
  if (!text || typeof text !== 'string') return `${prefix}unknown-${Math.random()}`;
  let id = text.trim().replace(/[^\w\s-]/g, '').replace(/\s+/g, '-').toLowerCase();
  if (id.length > 60) id = id.substring(0, 60);
  if (!id) return `${prefix}empty-${Math.random()}`;
  return `${prefix}${id}`;
}

async function processGraphData() {
  const videos = await api.videos.list(0, 500);
  const channels = await api.channels.list();

  const nodeMap = new Map();

  const internetNode = { id: "Internet", group: "internet", name: "The Internet" };
  nodes.push(internetNode);
  nodeMap.set(internetNode.id, internetNode);

  const youtubeNode = { id: "YouTube", group: "website", name: "YouTube" };
  nodes.push(youtubeNode);
  nodeMap.set(youtubeNode.id, youtubeNode);
  links.push({ source: internetNode.id, target: youtubeNode.id });

  for (const channel of channels) {
    const channelId = channel.id;
    if (!nodeMap.has(channelId)) {
      nodeMap.set(channelId, { ...channel, group: "channel" });
      nodes.push(nodeMap.get(channelId));
      links.push({ source: youtubeNode.id, target: channelId });
    }
  }

  for (const video of videos) {
    const videoNodeId = video.id;
    const channelId = video.channel_id;

    if (!nodeMap.has(videoNodeId)) {
      const videoNode = {
        id: videoNodeId,
        group: "video",
        name: video.title,
        data: { url: video.url, watchedAt: video.watched_at }
      };
      nodeMap.set(videoNodeId, videoNode);
      nodes.push(videoNode);
      links.push({ source: channelId, target: videoNodeId });
    }
  }

  console.log(`Graph: ${nodes.length} nodes, ${links.length} links`);
}

function initGraph() {
  const container = document.getElementById('graph-container');
  const width = container.clientWidth;
  const height = container.clientHeight;

  d3.select('#graph-container svg').remove();

  svg = d3.select('#graph-container')
    .append('svg')
    .attr('width', width)
    .attr('height', height);

  g = svg.append('g');

  tooltip = d3.select('#tooltip');

  const colorScale = d3.scaleOrdinal(d3.schemeCategory10)
    .domain(["internet", "website", "channel", "video"]);

  simulation = d3.forceSimulation(nodes)
    .force("link", d3.forceLink(links).id(d => d.id).distance(80).strength(0.9))
    .force("charge", d3.forceManyBody().strength(-350))
    .force("center", d3.forceCenter(width / 2, height / 2))
    .force("collide", d3.forceCollide().radius(d => getNodeRadius(d.group) + 8).iterations(3));

  const zoom = d3.zoom()
    .scaleExtent([0.1, 10])
    .on('zoom', (event) => {
      g.attr('transform', event.transform);
      const scale = event.transform.k;
      nodeElements.selectAll('text')
        .style('display', scale > 0.4 ? 'inline' : 'none');
    });
  svg.call(zoom);

  linkElements = g.append('g')
    .attr('class', 'links')
    .selectAll('line')
    .data(links)
    .join('line')
    .attr('class', 'link');

  nodeElements = g.append('g')
    .attr('class', 'nodes')
    .selectAll('g.node')
    .data(nodes, d => d.id)
    .join('g')
    .attr('class', 'node')
    .call(d3.drag()
      .on('start', dragstarted)
      .on('drag', dragged)
      .on('end', dragended));

  nodeElements.append('circle')
    .attr('r', d => getNodeRadius(d.group))
    .attr('fill', d => colorScale(d.group));

  nodeElements.append('text')
    .attr('y', d => -(getNodeRadius(d.group) + 6))
    .text(d => {
      const label = d.name || d.id;
      return label.length > 20 ? label.substring(0, 18) + '...' : label;
    })
    .style('display', 'none');

  nodeElements
    .on('mouseover', handleMouseOver)
    .on('mousemove', handleMouseMove)
    .on('mouseout', handleMouseOut);

  simulation.on('tick', ticked);
}

function ticked() {
  linkElements
    .attr('x1', d => d.source.x)
    .attr('y1', d => d.source.y)
    .attr('x2', d => d.target.x)
    .attr('y2', d => d.target.y);

  nodeElements
    .attr('transform', d => `translate(${d.x},${d.y})`);
}

function dragstarted(event, d) {
  if (!event.active) simulation.alphaTarget(0.3).restart();
  d.fx = d.x;
  d.fy = d.y;
}

function dragged(event, d) {
  d.fx = event.x;
  d.fy = event.y;
}

function dragended(event, d) {
  if (!event.active) simulation.alphaTarget(0);
  d.fx = null;
  d.fy = null;
}

function handleMouseOver(event, d) {
  tooltip.style('opacity', 1);
  let html = `<strong>${d.name || d.id}</strong><br/>Type: ${d.group}`;
  if (d.group === 'video' && d.data?.url) {
    html += `<br/><a href="${d.data.url}" target="_blank" style="color: #80bfff;">Open</a>`;
  }
  if (d.group === 'channel' && d.url) {
    html += `<br/><a href="${d.url}" target="_blank" style="color: #80bfff;">Channel</a>`;
  }
  tooltip.html(html);

  linkElements.style('stroke-opacity', l =>
    (l.source.id === d.id || l.target.id === d) ? 1 : 0.2);
  nodeElements.style('opacity', n =>
    (n.id === d.id || isConnected(d, n)) ? 1 : 0.3);
}

function handleMouseMove(event) {
  tooltip
    .style('left', (event.pageX + 15) + 'px')
    .style('top', (event.pageY + 15) + 'px');
}

function handleMouseOut() {
  tooltip.style('opacity', 0);
  linkElements.style('stroke-opacity', 0.5);
  nodeElements.style('opacity', 1);
}

function isConnected(a, b) {
  return links.some(l =>
    (l.source.id === a.id && l.target.id === b.id) ||
    (l.source.id === b.id && l.target.id === a.id)
  );
}

export async function initGraphView() {
  nodes = [];
  links = [];

  try {
    await processGraphData();
    initGraph();
  } catch (err) {
    console.error('Graph init error:', err);
    document.getElementById('graph-container').innerHTML =
      '<p style="color: #ff6b6b; padding: 20px;">Error loading graph data. Upload your history first.</p>';
  }
}
```

- [ ] **Step 2: Commit**

```bash
cd brainweb-v2
git add frontend/src/views/graph.js
git commit -m "feat: add D3.js graph visualization view"
```

---

### Task 8: Frontend - Timeline View

**Files:**
- Create: `frontend/src/views/timeline.js`

- [ ] **Step 1: Create frontend/src/views/timeline.js**

```javascript
import { api } from '../api.js';

export async function initTimelineView() {
  const container = document.getElementById('timeline-container');

  try {
    const timeline = await api.history.timeline();

    if (Object.keys(timeline).length === 0) {
      container.innerHTML = '<p style="color: #b0b0b0; padding: 20px;">No timeline data. Upload your history first.</p>';
      return;
    }

    const maxCount = Math.max(...Object.values(timeline));
    const days = Object.keys(timeline).sort();

    const html = `
      <div class="timeline-stats">
        <div class="stat-card">
          <h3>Total Days</h3>
          <div class="value">${days.length}</div>
        </div>
        <div class="stat-card">
          <h3>Most Active Day</h3>
          <div class="value">${Object.entries(timeline).sort((a,b) => b[1] - a[1])[0]?.[1] || 0} videos</div>
        </div>
      </div>
      <h3 style="margin: 20px 0 10px;">Activity Heatmap (Last 365 days)</h3>
      <div class="timeline-grid" id="timeline-grid"></div>
      <div class="timeline-legend">
        <span>Less</span>
        <div class="timeline-day"></div>
        <div class="timeline-day level-1"></div>
        <div class="timeline-day level-2"></div>
        <div class="timeline-day level-3"></div>
        <div class="timeline-day level-4"></div>
        <span>More</span>
      </div>
    `;

    container.innerHTML = html;

    const grid = document.getElementById('timeline-grid');

    const today = new Date();
    const oneYearAgo = new Date(today.getTime() - 365 * 24 * 60 * 60 * 1000);

    for (let d = new Date(oneYearAgo); d <= today; d.setDate(d.getDate() + 1)) {
      const dateStr = d.toISOString().split('T')[0];
      const count = timeline[dateStr] || 0;

      let level = 0;
      if (count > 0) level = 1;
      if (count > maxCount * 0.25) level = 2;
      if (count > maxCount * 0.5) level = 3;
      if (count > maxCount * 0.75) level = 4;

      const dayEl = document.createElement('div');
      dayEl.className = `timeline-day level-${level}`;
      dayEl.title = `${dateStr}: ${count} videos`;
      grid.appendChild(dayEl);
    }
  } catch (err) {
    console.error('Timeline error:', err);
    container.innerHTML = '<p style="color: #ff6b6b; padding: 20px;">Error loading timeline.</p>';
  }
}
```

- [ ] **Step 2: Add timeline CSS to main.css**

Add these styles to `frontend/src/styles/main.css`:

```css
.timeline-stats {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
}

.timeline-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 3px;
  max-width: 900px;
}

.timeline-day {
  width: 14px;
  height: 14px;
  border-radius: 2px;
  background: var(--bg-tertiary);
  cursor: pointer;
  transition: transform 0.1s;
}

.timeline-day:hover {
  transform: scale(1.2);
}

.timeline-day.level-1 { background: #0d5148; }
.timeline-day.level-2 { background: #168a7a; }
.timeline-day.level-3 { background: #00bcd4; }
.timeline-day.level-4 { background: #00e5ff; }

.timeline-legend {
  display: flex;
  align-items: center;
  gap: 5px;
  margin-top: 15px;
  color: var(--text-secondary);
  font-size: 12px;
}
```

- [ ] **Step 3: Commit**

```bash
cd brainweb-v2
git add frontend/src/views/timeline.js frontend/src/styles/main.css
git commit -m "feat: add timeline view with heatmap"
```

---

### Task 9: Frontend - Dashboard View

**Files:**
- Create: `frontend/src/views/dashboard.js`

- [ ] **Step 1: Create frontend/src/views/dashboard.js**

```javascript
import { api } from '../api.js';
import { formatDuration } from '../utils.js';

export async function initDashboardView() {
  const container = document.getElementById('dashboard-container');

  try {
    const [overview, topChannels, daily] = await Promise.all([
      api.stats.overview(),
      api.stats.topChannels(10),
      api.stats.daily()
    ]);

    if (overview.total_videos === 0) {
      container.innerHTML = '<p style="color: #b0b0b0; padding: 20px;">No stats yet. Upload your history first.</p>';
      return;
    }

    const watchHours = Math.round(overview.total_watch_time_seconds / 3600);

    const html = `
      <div class="stats-grid">
        <div class="stat-card">
          <h3>Total Videos</h3>
          <div class="value">${overview.total_videos.toLocaleString()}</div>
        </div>
        <div class="stat-card">
          <h3>Channels</h3>
          <div class="value">${overview.total_channels.toLocaleString()}</div>
        </div>
        <div class="stat-card">
          <h3>Watch Time</h3>
          <div class="value">${watchHours.toLocaleString()}h</div>
        </div>
        <div class="stat-card">
          <h3>Avg/Day</h3>
          <div class="value">${Math.round(overview.total_videos / (daily.length || 1))}</div>
        </div>
      </div>

      <div class="dashboard-section">
        <h3>Top Channels by Watch Time</h3>
        <div class="channels-list" id="top-channels"></div>
      </div>

      <div class="dashboard-section">
        <h3>Daily Activity (Last 30 Days)</h3>
        <div class="activity-chart" id="activity-chart"></div>
      </div>
    `;

    container.innerHTML = html;

    const channelsList = document.getElementById('top-channels');
    topChannels.forEach((ch, i) => {
      const row = document.createElement('div');
      row.className = 'channel-row';
      row.innerHTML = `
        <span class="rank">#${i + 1}</span>
        <span class="name">${ch.channel_name}</span>
        <span class="count">${ch.video_count} videos</span>
        <span class="time">${formatDuration(ch.total_watch_time)}</span>
      `;
      channelsList.appendChild(row);
    });

    const chartContainer = document.getElementById('activity-chart');
    const last30 = daily.slice(-30);
    const maxDaily = Math.max(...last30.map(d => d.video_count), 1);

    const chartHtml = last30.map(d => {
      const height = (d.video_count / maxDaily) * 100;
      return `<div class="bar" style="height: ${height}%" title="${d.date}: ${d.video_count} videos"></div>`;
    }).join('');

    chartContainer.innerHTML = `<div class="bar-chart">${chartHtml}</div>`;
  } catch (err) {
    console.error('Dashboard error:', err);
    container.innerHTML = '<p style="color: #ff6b6b; padding: 20px;">Error loading dashboard.</p>';
  }
}
```

- [ ] **Step 2: Add dashboard CSS to main.css**

```css
.dashboard-section {
  margin-top: 30px;
}

.dashboard-section h3 {
  margin-bottom: 15px;
  color: var(--text-primary);
}

.channels-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.channel-row {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 12px 16px;
  background: var(--bg-secondary);
  border-radius: 8px;
}

.channel-row .rank {
  color: var(--accent);
  font-weight: 600;
  min-width: 30px;
}

.channel-row .name {
  flex: 1;
  font-weight: 500;
}

.channel-row .count {
  color: var(--text-secondary);
  font-size: 14px;
}

.channel-row .time {
  color: var(--secondary);
  font-weight: 600;
}

.bar-chart {
  display: flex;
  align-items: flex-end;
  gap: 2px;
  height: 150px;
  padding: 20px;
  background: var(--bg-secondary);
  border-radius: 8px;
}

.bar-chart .bar {
  flex: 1;
  background: var(--accent);
  border-radius: 2px 2px 0 0;
  min-width: 8px;
  transition: opacity 0.2s;
}

.bar-chart .bar:hover {
  opacity: 0.8;
}
```

- [ ] **Step 3: Commit**

```bash
cd brainweb-v2
git add frontend/src/views/dashboard.js
git commit -m "feat: add statistics dashboard view"
```

---

### Task 10: Frontend - Search View

**Files:**
- Create: `frontend/src/views/search.js`

- [ ] **Step 1: Create frontend/src/views/search.js**

```javascript
import { api } from '../api.js';
import { debounce, formatDate } from '../utils.js';

export function initSearchView() {
  const searchInput = document.getElementById('searchInput');
  const resultsContainer = document.getElementById('search-results');

  if (!searchInput) return;

  const performSearch = debounce(async (query) => {
    if (!query || query.length < 2) {
      resultsContainer.innerHTML = '<p style="color: #b0b0b0;">Type at least 2 characters to search...</p>';
      return;
    }

    try {
      const results = await api.videos.search(query);

      if (results.length === 0) {
        resultsContainer.innerHTML = '<p style="color: #b0b0b0;">No results found.</p>';
        return;
      }

      resultsContainer.innerHTML = results.map(v => `
        <div class="search-result">
          <h4><a href="${v.url}" target="_blank" style="color: var(--accent); text-decoration: none;">${v.title}</a></h4>
          <p>Channel: ${v.channel_id.replace('channel-', '')}</p>
          <p>Watched: ${formatDate(v.watched_at)}</p>
        </div>
      `).join('');
    } catch (err) {
      console.error('Search error:', err);
      resultsContainer.innerHTML = '<p style="color: #ff6b6b;">Search failed.</p>';
    }
  }, 300);

  searchInput.addEventListener('input', (e) => performSearch(e.target.value));
}
```

- [ ] **Step 2: Commit**

```bash
cd brainweb-v2
git add frontend/src/views/search.js
git commit -m "feat: add search view with debounced API calls"
```

---

### Task 11: Sample Data + Testing

**Files:**
- Create: `data/sample_data.json`
- Create: `data/.gitkeep`

- [ ] **Step 1: Create sample data**

```json
{
  "videos": [
    {
      "id": "video-dQw4w9WgXcQ",
      "title": "Never Gonna Give You Up",
      "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
      "channel_id": "channel-rickastley",
      "watched_at": "2024-01-15T10:30:00Z",
      "duration": 215,
      "thumbnail": "https://img.youtube.com/vi/dQw4w9WgXcQ/mqdefault.jpg"
    },
    {
      "id": "video-jNQXAC9IVRw",
      "title": "Me at the zoo",
      "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
      "channel_id": "channel-jawed",
      "watched_at": "2024-01-10T14:20:00Z",
      "duration": 19,
      "thumbnail": "https://img.youtube.com/vi/jNQXAC9IVRw/mqdefault.jpg"
    },
    {
      "id": "video-kJQP7kiw5Fk",
      "title": "Despacito",
      "url": "https://www.youtube.com/watch?v=kJQP7kiw5Fk",
      "channel_id": "channel-luisfonsi",
      "watched_at": "2024-02-20T18:45:00Z",
      "duration": 282,
      "thumbnail": "https://img.youtube.com/vi/kJQP7kiw5Fk/mqdefault.jpg"
    },
    {
      "id": "video-9bZkp7q19f0",
      "title": "Gangnam Style",
      "url": "https://www.youtube.com/watch?v=9bZkp7q19f0",
      "channel_id": "channel-psy",
      "watched_at": "2024-03-05T09:15:00Z",
      "duration": 252,
      "thumbnail": "https://img.youtube.com/vi/9bZkp7q19f0/mqdefault.jpg"
    }
  ],
  "channels": [
    {
      "id": "channel-rickastley",
      "name": "RickAstleyVEVO",
      "url": "https://www.youtube.com/channel/UCuAXFkgsw1L7xaCfnd5JJOA",
      "video_count": 1,
      "total_watch_time": 215
    },
    {
      "id": "channel-jawed",
      "name": "jawed",
      "url": "https://www.youtube.com/channel/UCn8T916lFqTiR0G41dTM8jg",
      "video_count": 1,
      "total_watch_time": 19
    },
    {
      "id": "channel-luisfonsi",
      "name": "LuisFonsiVEVO",
      "url": "https://www.youtube.com/channel/UCzyJdWBjD9W6Fp2EGYRIyKA",
      "video_count": 1,
      "total_watch_time": 282
    },
    {
      "id": "channel-psy",
      "name": "Psy",
      "url": "https://www.youtube.com/channel/UCr8mpyPIuS2ueE11U1Ax92w",
      "video_count": 1,
      "total_watch_time": 252
    }
  ]
}
```

- [ ] **Step 2: Update extractor to save data properly**

Modify `backend/extractor.py` to also save the data to JSON files after extraction.

- [ ] **Step 3: Commit**

```bash
cd brainweb-v2
git add data/
git commit -m "feat: add sample data for testing"
```

---

### Task 12: Final Integration & Run

- [ ] **Step 1: Run both servers**

```bash
# Terminal 1 - Backend
cd brainweb-v2/backend
uvicorn main:app --reload --port 8000

# Terminal 2 - Frontend
cd brainweb-v2/frontend
npm run dev
```

- [ ] **Step 2: Test the full flow**

1. Open http://localhost:3000
2. Check all views render
3. Upload watch-history.html or use sample data
4. Verify graph, timeline, dashboard work

- [ ] **Step 3: Build production**

```bash
cd brainweb-v2/frontend
npm run build
```

- [ ] **Step 4: Final commit**

```bash
cd brainweb-v2
git add -A
git commit -m "feat: complete BrainWeb 2.0 implementation"
```

---

## Plan Complete

**Plan saved to** `docs/superpowers/plans/2026-04-27-brainweb-v2-implementation.md`

**Two execution options:**

1. **Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

2. **Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

Which approach?