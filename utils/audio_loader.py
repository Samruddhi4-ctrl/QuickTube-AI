import yt_dlp
import whisper
import imageio_ffmpeg
import os
import shutil

def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'audio.%(ext)s',
        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return "audio.webm"


def transcribe_audio(file_path):
    # Ensure ffmpeg binary is discoverable for Whisper on Windows.
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    ffmpeg_dir = os.path.dirname(ffmpeg_exe)
    ffmpeg_cmd = os.path.join(ffmpeg_dir, "ffmpeg.exe")

    # imageio ships ffmpeg with a versioned filename, but Whisper invokes "ffmpeg".
    if not os.path.exists(ffmpeg_cmd):
        shutil.copy2(ffmpeg_exe, ffmpeg_cmd)

    os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")

    model = whisper.load_model("base")
    result = model.transcribe(file_path)
    return result["text"]


def get_transcript_from_audio(url):
    file_path = download_audio(url)
    text = transcribe_audio(file_path)
    return text