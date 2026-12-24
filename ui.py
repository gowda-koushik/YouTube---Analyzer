import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🎥",
    layout="centered"
)

st.title("🎥 AI YouTube Video Analyzer")
st.write("Get structured summaries, key insights, and explanations from YouTube videos.")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

video_url = st.text_input(
    "Enter YouTube video link",
    placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("Analyze Video"):
    if not video_url.strip():
        st.warning("Please enter a YouTube video URL.")
    elif "youtube.com/" not in video_url and "youtu.be/" not in video_url:
        st.error("Please enter a valid YouTube URL.")
    else:
        try:
            agent = get_agent()

            with st.spinner("Analyzing your video..."):
                response = agent.run(
                    f"Analyze this video: {video_url}"
                )

            st.success("Analysis completed!")
            st.markdown("## Analysis Report")
            st.markdown(response.content)

        except Exception as e:
            st.error(f"Analysis failed: {e}")
