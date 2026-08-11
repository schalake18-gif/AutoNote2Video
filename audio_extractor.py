import subprocess
import os


def extract_audio(video_path):
    output_path = "audio/audio.wav"

    os.makedirs("audio", exist_ok=True)

    if not os.path.exists(video_path):
        print("Video file does not exist.")
        return None

    command = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-vn",
        "-acodec",
        "pcm_s16le",
        "-ar",
        "16000",
        "-ac",
        "1",
        output_path
    ]

    try:
        subprocess.run(
            command,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        if os.path.exists(output_path):
            return output_path

        return None

    except subprocess.CalledProcessError as e:
        print("FFmpeg audio extraction failed.")
        print(e)
        return None