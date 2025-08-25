# 💖 Love Capsule — a cute time‑locked love notes app

A tiny Flask web app where you can write love notes that unlock on a future date/time. Perfect gift for your boyfriend — share a secret link and the note reveals itself with a countdown. ✨

## Features
- Create a love note with a title, message, and unlock date/time
- Each note gets a unique secret link (unguessable token)
- Shows a countdown if opened early; reveals the message after the unlock time
- Simple, pretty UI — easy to run locally or host anywhere that runs Python

## Quickstart

```bash
# 1) Clone or extract, then in the project folder:
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt

# 2) (Optional) set your name to sign notes
echo "AUTHOR_NAME=Your Name" > .env

# 3) Run
python app.py
# App will start on http://127.0.0.1:5000/
```

## Create your first note
- Open the app in your browser
- Click "New Love Note"
- Fill in the form and pick a future reveal time
- After saving, copy the secret link and send it to your bf 💌

## Project structure
```
love-capsule/
├─ app.py
├─ requirements.txt
├─ README.md
├─ LICENSE
├─ .gitignore
├─ templates/
│  ├─ base.html
│  ├─ index.html
│  ├─ new_note.html
│  ├─ list.html
│  └─ view_note.html
└─ static/
   └─ style.css
```

## Deploy (optional)
- **Render / Railway / Fly.io / Heroku**: create a Python app, set `PORT` env if needed, and run `python app.py`.
- SQLite database file (`database.db`) is created automatically. For ephemeral hosts, use persistent volumes or switch to a hosted DB if needed.

## Publish on GitHub
1. Create a new repository on GitHub. Suggested name: `love-capsule` and description: “A tiny Flask app for time‑locked love notes 💖”
2. Initialize and push:
```bash
git init
git add .
git commit -m "feat: initial Love Capsule app"
git branch -M main
git remote add origin https://github.com/<your-username>/love-capsule.git
git push -u origin main
```

## Security notes
- Links are protected by long random tokens (unguessable), but this is not a replacement for authentication. Don’t put very sensitive info in notes.
- If you need password protection, add a shared passphrase field and check it on `/n/<token>`.

## License
MIT — do anything, just keep the license. Happy loving! 💘