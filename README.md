# 🎙️ Blog to Podcast Generator

Turn any blog URL into a **conversational podcast script + realistic AI voice audio** using Firecrawl, Gemini, and ElevenLabs.

---

## 🚀 Features

* 🔥 Scrape blog content from any URL
* 🤖 Convert blog into friendly podcast-style script (Gemini 2.5 Flash)
* 🎧 Generate realistic AI voice (ElevenLabs)
* ⚡ FastAPI backend
* 🌐 Simple static frontend
* 🖥️ Auto-open browser on startup
* 📦 Returns script + Base64 audio

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Google Gemini API
* ElevenLabs API
* Firecrawl API
* HTML + JavaScript

---

## 📂 Project Structure

```
blog-to-podcast/
│
├── main.py
├── static/
│└── index.html
├── requirements.txt
├── script.js
├── style.css
└── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/blog-to-podcast.git
cd blog-to-podcast
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash

pip install -r requirements.txt
```

---

## 🔑 Required API Keys

You need:

* 🔥 Firecrawl API Key → https://firecrawl.dev
* 🤖 Gemini API Key → https://aistudio.google.com
* 🎧 ElevenLabs API Key → https://elevenlabs.io

These keys are entered through the frontend UI.

⚠️ Do NOT expose API keys in production.

---

## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

Browser opens automatically.

---

## 📡 API Endpoint

### POST `/generate`

### Request Body

```json
{
  "url": "https://example.com/blog",
  "firecrawl_key": "your_firecrawl_key",
  "gemini_key": "your_gemini_key",
  "elevenlabs_key": "your_elevenlabs_key"
}
```

### Response

```json
{
  "script": "Generated podcast script...",
  "audio": "base64_encoded_audio_string"
}
```

---

## 🧠 How It Works

1. Firecrawl scrapes blog → returns markdown
2. Gemini converts blog → podcast script
3. ElevenLabs converts script → realistic voice
4. API returns script + base64 audio

---

## 🔐 Production Recommendations

* Store API keys using environment variables
* Add rate limiting
* Add authentication
* Deploy on Render / Railway / AWS / VPS

---

## 💡 Future Improvements

* Multiple voice selection
* Language selection
* Download audio as MP3
* Background music support
* Docker support

---

