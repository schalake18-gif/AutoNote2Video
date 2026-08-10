import streamlit as st

st.set_page_config(
    page_title="AI YouTube Learning Assistant",
    page_icon="🎥"
)

st.title("🎥 AI YouTube Learning Assistant")

st.write(
    "Automatic YouTube Video Summarization, "
    "Note Generation and Recap Video Synthesis"
)

youtube_url = st.text_input(
    "Enter YouTube Video URL"
)

if st.button("Generate"):
    if youtube_url:
        st.success("YouTube URL received!")
        st.write(youtube_url)
    else:
        st.warning("Please enter a YouTube URL.")