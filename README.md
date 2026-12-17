# Seraphine Diary

A cozy, book-themed personal diary and emotional support web application built with **Python/Flask**, **SQLite**, **HTML/Jinja2**, **CSS**, and **vanilla JavaScript**.

Seraphine Diary gives you a quiet space to record your thoughts and moods, play comforting music from YouTube, and chat with **Seraphine**, a context-aware companion that remembers your profile details and happier diary moments.

---

## Features

- **Personalized Onboarding (`/setup`)**  
  Set up your profile with your name, age, favorite color, favorite food, hobby, and preferred diary theme. Includes server-side validation and persists to SQLite.
- **Book-Themed Diary & Mood Tracking (`/`)**  
  Write diary entries with timestamps and moods, review past memories, and keep your favorites close in the sidebar.
- **Three Switchable Themes**  
  Choose between `parchment`, `midnight`, and `rose` themes powered by CSS variables tied to your saved profile.
- **Integrated YouTube Music Corner**  
  Paste a YouTube link (`youtu.be`, `youtube.com/watch?v=...`, `m.youtube.com`, `/embed/`) or a raw 11-character video ID to load and play music right beside your diary.
- **Seraphine AI Companion (`/mood-ai` & `/api/mood-ai`)**  
  Talk with Seraphine in a calm, dedicated chat page. Replies are personalized using your name, favorite food, hobby, and past positive diary entries.

---

## Tech Stack

- **Backend:** Python 3, Flask, SQLite3
- **Frontend:** HTML5, Jinja2 Templates, CSS3 (Flexbox & Grid, CSS Custom Properties)
- **Scripting:** Vanilla JavaScript (`fetch` API, safe DOM rendering, URL parsing)

---

## Project Structure

```text
Seraphine Diary/
├── app.py                # Flask app, routing, validation, and /api/mood-ai endpoint
├── database.py           # SQLite initialization and CRUD helpers
├── static/
│   ├── style.css         # Responsive book layout and theme styles (parchment, midnight, rose)
│   └── script.js         # Seraphine chat fetch logic & YouTube iframe loader
├── templates/
│   ├── setup.html        # First-time profile onboarding page
│   ├── diary.html        # Main diary, mood tracker, and YouTube Music Corner
│   └── mood-ai.html      # Seraphine's Corner companion chat page
└── README.md
```

*(Note: Ensure your companion template filename matches `render_template("mood-ai.html", ...)` in `app.py`.)*

---

## Getting Started

### 1. Prerequisites
- Python 3.8+ installed
- `pip` available in your terminal

### 2. Install Dependencies
```bash
pip install flask
```

### 3. Run the Application
From the project root folder:
```bash
python app.py
```

Open your browser and go to:
```text
http://127.0.0.1:5000
```

On your first visit, you will be redirected to `/setup` to create your profile.

---

## API Endpoint

### `POST /api/mood-ai`
Sends a message to Seraphine and returns a context-aware reply.

**Request Body:**
```json
{
  "message": "I am feeling a little sad today"
}
```

**Success Response (`200 OK`):**
```json
{
  "reply": "I'm sorry you're feeling this way, <name>. You don't have to hide your feelings from me..."
}
```

**Error Responses:**
- `400 Bad Request` — Message is missing, empty, or not text.
- `404 Not Found` — Profile has not been created yet.

---

## Usage Tips

- **Hard Refresh After Static Changes:** If you edit `static/script.js` or `static/style.css` and don't see updates immediately, press `Ctrl + F5` in your browser to clear the cached file.
- **YouTube Embedding:** Some uploaders or record labels disable external embedding on specific videos; if an embed won't play, try a different upload or video link.
- **Keep `database.py` Data Local:** Your SQLite database file stores your personal profile and diary entries locally on your machine.

---

## Future Ideas

- Handle punctuation when matching chat keywords (e.g., `"hi!"`, `"hey,"`).
- Add YouTube Shorts and Live URL support in `script.js`.
- Add edit/delete controls for diary entries and theme switching from the main diary page.