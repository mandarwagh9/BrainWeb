# 🧠 Brain‑Web  
**Turn your YouTube watch history into an explorable knowledge graph.**  

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)  
[![D3.js](https://img.shields.io/badge/D3‑js-v7‑orange)](https://d3js.org/)  
[![Python](https://img.shields.io/badge/Python-3.8%2B-brightgreen)](https://www.python.org/)

---

## 🚀 Overview

Brain‑Web is a web‑based prototype that ingests your YouTube Watch History (via Google Takeout), extracts video & channel metadata, and renders it as a **force‑directed graph**:

```

Internet → YouTube → Channels → Videos

```

- Understand your viewing patterns  
- Explore relationships between channels & topics  
- Lay groundwork for a personal “brain map” of the web

---

## 📂 Project Structure

```

.
├── README.md
├── extractor.py               # Parse Takeout HTML → JSON
├── watch-history.html         # Raw YouTube history (from Google Takeout)
├── search-history.html        # (Optional) Raw YouTube search history
├── my\_youtube\_data.json       # Sample/cleaned JSON
├── index.html                 # D3.js + file‑input visualizer
├── Screenshot 2025-05-23 205718.png
├── Screenshot 2025-05-23 221725.png
└── LICENSE

```

---

## 🛠️ Prerequisites

- **Python 3.8+**  
- **Modern Browser** (Chrome, Firefox, Edge…)  
- **Internet** (for D3.js CDN)

- ## 📥 Get Your YouTube History

1. **Open Google Takeout**  
   Visit [https://takeout.google.com](https://takeout.google.com) and sign in with your Google account.

2. **Select Data to Export**  
   - Click **“Deselect all”**.  
   - Scroll down and check **“YouTube and YouTube Music”** only.

3. **Configure Export**  
   - Delivery method: **Download link via email**  
   - Frequency: **Export once**  
   - File type & size: leave defaults (`.zip`)

4. **Create & Download**  
   - Click **“Create export”**.  
   - Google will email you a download link—this can take several minutes to hours.

5. **Extract History HTML**  
   - Unzip the download.  
   - Locate `Takeout/YouTube and YouTube Music/history/watch-history.html`.

6. **(Optional) Also grab search history**  
   - Inside the same Takeout, find `search-history.html` to visualize your YouTube search activity.

---

## 📝 Extract Data (HTML → JSON)

Run the Python script to convert your `watch-history.html` into JSON:


---

## ⚙️ Installation & Setup

1. **Clone the repo**  
   ```bash
   git clone https://github.com/mandarwagh9/Brain-Web.git
   cd Brain-Web


2. **(Optional) Create a virtualenv**

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate.bat  # Windows
   ```

3. **Install dependencies** (only if you extend `extractor.py`)

   ```bash
   pip install beautifulsoup4 lxml
   ```

---

## 📝 Extract Data (HTML → JSON)

Run the Python script to convert your `watch-history.html` into JSON:

```bash
python extractor.py \
  --input watch-history.html \
  --output my_youtube_data.json
```

> **What this does:**
>
> * Parses each `<div class="content-cell">` entry
> * Extracts `title`, `url`, `channel`, `channelUrl`, `watchedAt`
> * Outputs a clean `my_youtube_data.json` array

---

## 🎨 Visualize (JSON → Graph)

1. **Serve locally** (recommended for file inputs):

   ```bash
   python -m http.server 8000
   ```
2. **Open** your browser at `http://localhost:8000/index.html`
3. **Click “Choose File”**, select **my\_youtube\_data.json**
4. **Interact**: drag, zoom, hover for tooltips

---

## 🔍 Features

* **Dynamic Node Types**

  * **Internet** (root)
  * **YouTube** (site)
  * **Channels** (branch nodes)
  * **Videos** (leaf nodes)
* **Force‑directed layout** with zoom & pan
* **Tooltips** show titles and metadata
* **Automatic JSON ingestion** via `<input type="file">`

---

## 👀 Screenshots

![Initial Graph View](./Screenshot%202025-05-23%20205718.png)
*Exploring channels and videos from your history.*

![Hover Tooltip](./Screenshot%202025-05-23%20221725.png)
*Detailed metadata on hover.*

---

## 🔮 Future Enhancements

* ⏳ **Timeline slider** to filter by date
* 🏷️ **Topic inference** & color clustering
* 📊 **Analytics dashboard** (most-watched, peak times)
* 🌐 **Integrate additional sources** (Wikipedia, bookmarks…)
* 📥 **Export graph** (PNG / JSON)

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Commit your changes (`git commit -m "Add XYZ"`)
4. Push to the branch (`git push origin feat/my-feature`)
5. Open a Pull Request

Please follow the [Google Style Guide for JavaScript](https://google.github.io/styleguide/jsguide.html) and [PEP8 for Python](https://www.python.org/dev/peps/pep-0008/) when editing.

---

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

> Built with ❤️ by [@mandarwagh9](https://github.com/mandarwagh9)

```


