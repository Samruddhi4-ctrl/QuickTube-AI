from urllib.parse import parse_qs, urlparse
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound


def extract_video_id(url: str) -> str | None:
    parsed = urlparse(url.strip())
    host = parsed.netloc.lower().replace("www.", "")

    if host == "youtu.be":
        video_id = parsed.path.strip("/")
        return video_id[:11] if len(video_id) >= 11 else None

    if host in {"youtube.com", "m.youtube.com"}:
        if parsed.path == "/watch":
            query = parse_qs(parsed.query)
            value = query.get("v", [""])[0]
            return value[:11] if len(value) >= 11 else None

        if parsed.path.startswith("/shorts/") or parsed.path.startswith("/embed/"):
            parts = parsed.path.split("/")
            if len(parts) > 2:
                value = parts[2]
                return value[:11] if len(value) >= 11 else None

    return None


def get_youtube_transcript(url: str) -> str:
    video_id = extract_video_id(url)

    if not video_id:
        raise ValueError("Invalid YouTube URL.")

    try:
        # Works in ALL versions
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
    except Exception:
        raise RuntimeError(
            "Unable to fetch transcript. This video may have restricted or unavailable captions."
        )

    full_text = " ".join(item.get("text", "").strip() for item in transcript).strip()

    if not full_text:
        raise RuntimeError("Transcript is empty.")

    return full_text