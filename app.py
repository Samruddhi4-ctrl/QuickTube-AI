from flask import Flask, render_template, request
from utils.youtube_loader import get_youtube_transcript
from utils.summarizer import summarize_text

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    summary = None
    error = None
    youtube_url = ""

    if request.method == "POST":
        youtube_url = (request.form.get("youtube_url") or "").strip()

        try:
            # Fast path: use YouTube captions if available.
            transcript = get_youtube_transcript(youtube_url)
        except Exception:
            try:
                # Fallback: download audio and transcribe locally.
                from utils.audio_loader import get_transcript_from_audio
                transcript = get_transcript_from_audio(youtube_url)
            except Exception as fallback_exc:
                error = (
                    "Could not get transcript from captions or audio fallback. "
                    f"Details: {fallback_exc}"
                )
                return render_template(
                    "index.html", summary=summary, error=error, youtube_url=youtube_url
                )

        try:
            summary = summarize_text(transcript)
        except Exception as e:
            error = str(e)

    return render_template("index.html", summary=summary, error=error, youtube_url=youtube_url)


if __name__ == "__main__":
    app.run(debug=True, port=5000, host="0.0.0.0")