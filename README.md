# YouTube Video Summarizer (Ollama Local)

This project summarizes a YouTube video's transcript using only local Ollama model `llama3.2:1b`.
No OpenAI API, no Gemini API.

## Features
- Accepts YouTube URL (`watch`, `shorts`, `youtu.be`)
- Fetches transcript from YouTube captions
- Summarizes using local `llama3.2:1b`
- Shows clean summary with actionable takeaways

## Setup

1. Install Python dependencies:
   - `pip install -r requirements.txt`
2. Make sure Ollama is installed and running.
3. Pull and run model once:
   - `ollama run llama3.2:1b`

## Run

1. Start the Flask app:
   - `python start_server.py`
2. Open:
   - `http://127.0.0.1:5000`

## Notes
- If a video has no captions, transcript extraction will fail.
- Keep Ollama running while using the app.