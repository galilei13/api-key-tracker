[فارسی](README.fa.md)

# API Key Tracker

A lightweight, privacy-first local web app to manage your API keys and track their rate limit reset timers — all running on your own machine, no cloud required.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3%2B-black?logo=flask)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Why

When you juggle multiple AI API accounts (OpenAI, Anthropic, Gemini, etc.), it's easy to lose track of which key has hit its rate limit and when it resets. This tool gives you a single, always-open tab to:

- See all your keys at a glance with a masked preview
- Copy the full key to the clipboard on demand (it never appears in the page HTML)
- Set a countdown timer matching the reset time shown on the provider's dashboard
- Watch the timer count down in real time

---

## Features

- **Secure by design** — full API keys are never rendered in the DOM; they are fetched only at the moment you click Copy
- **Persistent timers** — reset times are stored as Unix timestamps so they survive browser refreshes and server restarts
- **Real-time countdown** — HH:MM:SS display updated every second
- **CRUD operations** — add, edit, and delete entries with a clean modal UI
- **Fully local** — the server binds to `127.0.0.1` only; nothing is exposed to your network
- **No database** — data is stored in a single `data.json` file you fully control
- **Zero dependencies beyond Flask** — no npm, no build step, no Docker

---

## Screenshot

> *(Add a screenshot here after your first run)*

---

## Requirements

- Python 3.8 or later
- pip

---

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/galilei13/api-key-tracker.git
cd api-key-tracker

# 2. (Optional) create a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
python3 server.py
# — or on macOS/Linux —
chmod +x start.sh && ./start.sh

# 5. Open in your browser
open http://localhost:5001
```

---

## Usage

### Adding a key
1. Click **Add New Key**
2. Enter the account name, the API key, and an optional rate-limit note (e.g. `500 RPM`)
3. Click **Add Key**

### Setting a timer
1. Find the row for the key that just hit its rate limit
2. Click **Start Timer**
3. Enter the hours and minutes shown on your provider's reset dashboard
4. Click **Set Timer** — the countdown starts immediately

### Copying a key
Click the copy icon next to the masked key preview. The full key is fetched from the server and written straight to the clipboard — it never touches the page HTML.

### Editing / deleting
Use the **Edit** and **Del** buttons at the right of each row.

---

## Project Structure

```
api-key-tracker/
├── server.py          # Flask backend — REST API + static file serving
├── app.html           # Single-file frontend (HTML + CSS + JS)
├── requirements.txt   # Python dependencies
├── start.sh           # Convenience launcher for macOS/Linux
└── data.json          # Created automatically on first run — DO NOT commit
```

---

## Security Notes

- `data.json` is listed in `.gitignore` — **never commit it**, it holds your real keys.
- The server only listens on `127.0.0.1` (localhost). It is not reachable from other machines on your network.
- If you need to run this on a shared or remote machine, add authentication before exposing any port.

---

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/keys` | List all entries (masked keys) |
| `POST` | `/api/keys` | Add a new entry |
| `PUT` | `/api/keys/:id` | Update name / key / note |
| `DELETE` | `/api/keys/:id` | Remove an entry |
| `GET` | `/api/keys/:id/key` | Fetch the full API key (clipboard use only) |
| `POST` | `/api/keys/:id/start-timer` | Set reset timer `{ hours, minutes }` |

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## License

[MIT](LICENSE)
