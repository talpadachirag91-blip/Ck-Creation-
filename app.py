
import streamlit as st
from datetime import datetime
import math

st.set_page_config(
    page_title="CK Creation | Song Visuals",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 CK Creation")
st.subheader("Song-to-Cinematic-Visuals Studio")
st.caption("Create cinematic storyboards and Grok prompts for your songs.")

st.info(
    "This prototype does not use a Grok API key. "
    "It creates prompts for use in the Grok app."
)

with st.form("song_form"):
    song_name = st.text_input("Song name")
    language = st.selectbox(
        "Song language",
        ["Gujarati", "Hindi", "Other"]
    )
    song_file = st.file_uploader(
        "Upload song (optional)",
        type=["mp3", "wav", "m4a", "ogg"]
    )
    lyrics = st.text_area(
        "Paste song lyrics",
        height=220,
        placeholder="Paste your song lyrics here..."
    )
    segment_seconds = st.selectbox(
        "Scene segment duration",
        [15, 30, 45, 60],
        index=1
    )
    visual_style = st.selectbox(
        "Visual style",
        [
            "Ultra-realistic cinematic",
            "Natural mobile-camera realism",
            "Epic mythological cinema",
            "Miniature World"
        ]
    )
    aspect_ratio = st.selectbox(
        "Video aspect ratio",
        ["16:9", "9:16"]
    )
    create = st.form_submit_button("Create Storyboard")

if create:
    if not lyrics.strip():
        st.error("Please paste the song lyrics first.")
    else:
        lines = [
            line.strip()
            for line in lyrics.splitlines()
            if line.strip()
        ]

        if not lines:
            lines = [lyrics.strip()]

        total_scenes = len(lines)
        st.session_state["scenes"] = []

        for i, line in enumerate(lines):
            start = i * segment_seconds
            end = start + segment_seconds

            prompt = f"""
Create a cinematic music-video scene.

Song: {song_name or "Untitled Song"}
Language: {language}
Lyrics for this scene: {line}

Visual style: {visual_style}
Aspect ratio: {aspect_ratio}

Create a visually rich, emotionally engaging scene
that matches the meaning and mood of the lyrics.

Use natural lighting, realistic textures,
believable expressions and cinematic composition.

Maintain consistent characters, clothing,
locations and visual continuity across scenes.

Camera movement should be smooth and purposeful.
Avoid random visual changes, distorted faces,
extra limbs, text overlays and watermarks.

Scene duration: {segment_seconds} seconds.
""".strip()

            st.session_state["scenes"].append({
                "number": i + 1,
                "start": start,
                "end": end,
                "lyrics": line,
                "prompt": prompt
            })

        st.success(f"Created {total_scenes} storyboard scenes.")

if "scenes" in st.session_state:
    scenes = st.session_state["scenes"]

    st.header("Your Cinematic Storyboard")

    output = []

    for scene in scenes:
        st.markdown("---")
        st.subheader(f"Scene {scene['number']}")
        st.caption(
            f"{scene['start']}s – {scene['end']}s"
        )
        st.write("**Lyrics:**", scene["lyrics"])
        st.text_area(
            "Grok Image / Video Prompt",
            scene["prompt"],
            height=230,
            key=f"prompt_{scene['number']}"
        )
        output.append(
            f"SCENE {scene['number']}\n"
            f"TIME: {scene['start']}s - {scene['end']}s\n"
            f"LYRICS: {scene['lyrics']}\n\n"
            f"{scene['prompt']}\n"
        )

    st.download_button(
        "Download All Scene Prompts",
        "\n\n".join(output),
        file_name="ck_creation_storyboard.txt",
        mime="text/plain"
  )
  
