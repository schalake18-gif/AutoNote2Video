import yt_dlp
import os


def download_video(url):
    output_path = "downloads"

    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
        "format": "bv*+ba/b",
        "merge_output_format": "mp4",
        "outtmpl": f"{output_path}/video.%(ext)s",
        "noplaylist": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        video_path = "downloads/video.mp4"

        if os.path.exists(video_path):
            return video_path

        return None

    except Exception as e:
        print(f"Download error: {e}")
        return None