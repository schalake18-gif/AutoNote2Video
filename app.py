import streamlit as st

from youtube_downloader import download_video
from audio_extractor import extract_audio


st.set_page_config(
    page_title="AutoNote2Video",
    page_icon="🎥"
)

st.title("🎥 AutoNote2Video")

st.write(
    "Automatic YouTube Video Summarization, "
    "Note Generation and Recap Video Synthesis"
)


url = st.text_input(
    "Enter YouTube URL",
    placeholder="https://www.youtube.com/watch?v=..."
)


if st.button("Process Video"):

    # --------------------------------
    # 1. Check empty URL
    # --------------------------------

    if not url.strip():

        st.error("❌ Please enter a YouTube URL.")

    else:

        # --------------------------------
        # 2. Download video
        # --------------------------------

        with st.spinner("Downloading video..."):

            video_path = download_video(url)

        if video_path:

            st.success("✅ Video downloaded successfully.")

            # --------------------------------
            # 3. Extract audio
            # --------------------------------

            with st.spinner("Extracting audio..."):

                audio_path = extract_audio(video_path)

            if audio_path:

                st.success("✅ Audio extracted successfully.")

                st.info(
                    "🎉 Video and audio processing completed!"
                )

            else:

                st.error(
                    "❌ Audio extraction failed. "
                    "Please check FFmpeg."
                )

        else:

            st.error(
                "❌ Video download failed. "
                "Please check the YouTube URL."
            )