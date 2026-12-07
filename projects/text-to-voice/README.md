# Python Text to Voice

A Flask web application that lets registered users generate MP3 speech from text using Google Text-to-Speech (gTTS).

## Features
- User registration and login
- Password hashing with Werkzeug
- MySQL-backed user records
- Server-side sessions
- Text-to-speech generation with selectable language
- Temporary generated MP3 files

## Requirements
- Python 3.10+
- MySQL server
- pip

## Installation
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create the database and import the schema:
```sql
CREATE DATABASE texto_voz CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
Import the SQL file in `database/` after reviewing it.

## Environment
Copy `.env.example` to `.env` and configure your local database values. Never commit the real `.env` or production credentials.
```bash
# Windows PowerShell
Copy-Item .env.example .env
# macOS / Linux
cp .env.example .env
```
The Flask secret key and MySQL settings are loaded from environment variables through `config.py`.

## Run locally
```bash
python texto_a_voz.py
```
Open http://127.0.0.1:5000. The current entry point enables Flask debug mode; do not expose it publicly. Use a production WSGI server and disable debug mode for deployment.

## Security and operational notes
- Set a strong, unique `SECRET_KEY`.
- Use a dedicated MySQL account with limited permissions, not the root account.
- Generated audio is written under `static/` and removed after a short delay.
- Flask filesystem session data is runtime data and should not be committed.
- gTTS calls an external service and requires internet access.
- Add CSRF protection, rate limiting, secure cookie settings, input limits, and production error handling before public deployment.

---
Maintained by [@xwcamor](https://github.com/xwcamor).
