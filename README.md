# 🧠 BrainWeb 2.0

**Turn your YouTube watch history into an explorable knowledge graph.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-blue)](https://fastapi.tiangolo.com/)
[![D3.js](https://img.shields.io/badge/D3-v7-orange)](https://d3js.org/)
[![Vite](https://img.shields.io/badge/Vite-5.0-brightgreen)](https://vitejs.dev/)

---

## 🚀 Overview

BrainWeb is a modern, full-stack web application that ingests your YouTube Watch History (via Google Takeout), extracts video & channel metadata, and renders it as multiple interactive visualizations:

- **Graph View** - Force-directed knowledge graph
- **Timeline View** - Calendar heatmap of your watching activity
- **Dashboard** - Statistics and insights
- **Search** - Find videos and channels quickly

```
Internet → YouTube → Channels → Videos
```

---

## 🛠️ Tech Stack

- **Frontend**: Vite + Vanilla JS + D3.js v7
- **Backend**: FastAPI (Python 3.8+)
- **Storage**: JSON files

---

## 📂 Project Structure

```
brainweb-v2/
├── backend/
│   ├── main.py              # FastAPI app
│   ├── extractor.py         # YouTube history parser
│   ├── config.py            # Configuration
│   ├── requirements.txt     # Python deps
│   ├── models/              # Pydantic schemas
│   ├── storage/             # JSON operations
│   └── routes/              # API endpoints
├── frontend/
│   ├── index.html           # Main HTML
│   ├── src/
│   │   ├── main.js          # Router + app
│   │   ├── api.js           # API client
│   │   ├── utils.js         # Utilities
│   │   ├── views/           # All views (graph, timeline, dashboard, search)
│   │   └── styles/          # CSS
│   ├── package.json
│   └── vite.config.js
├── data/                    # Data storage (gitignored)
│   ├── videos.json
│   └── channels.json
├── Screenshot 2025-05-23 205718.png
├── Screenshot 2025-05-23 221725.png
└── README.md
```

---

## 🚦 Quick Start

### 1. Get Your YouTube History

1. Visit [https://takeout.google.com](https://takeout.google.com) and sign in
2. Select **"YouTube and YouTube Music"** only
3. Download as `.zip`, extract
4. Find `Takeout/YouTube and YouTube Music/history/watch-history.html`

### 2. Run the App

**Backend** (port 8001):
```bash
cd brainweb-v2/backend
pip install -r requirements.txt
python -m uvicorn main:app --port 8001
```

**Frontend** (port 3000):
```bash
cd brainweb-v2/frontend
npm install
npm run dev
```

### 3. Use the App

1. Open **http://localhost:3000**
2. Click **"Upload History"** and select your `watch-history.html`
3. Explore Graph, Timeline, Dashboard, and Search views!

---

## 📡 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/videos` | List videos (paginated) |
| `GET /api/videos/search?q=query` | Search videos |
| `GET /api/channels` | List all channels |
| `GET /api/channels/{id}/videos` | Videos from a channel |
| `GET /api/history/timeline` | Timeline data for heatmap |
| `GET /api/stats/overview` | Total videos, channels, watch time |
| `GET /api/stats/top-channels` | Top channels by watch time |
| `POST /api/extract` | Upload and process HTML |

---

## 👀 Screenshots

![Graph View](./Screenshot%202025-05-23%20205718.png)
*Exploring channels and videos from your history.*

![Hover Tooltip](./Screenshot%202025-05-23%20221725.png)
*Detailed metadata on hover.*

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

> Built with ❤️ by [@mandarwagh9](https://github.com/mandarwagh9)