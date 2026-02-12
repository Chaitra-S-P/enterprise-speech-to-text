import streamlit as st
import os

from audio_recorder_streamlit import audio_recorder

from app.speech_engine import transcribe_audio
from app.validator import validate_transcript, transcript_confidence


# ----------------------------------
# ENTERPRISE PAGE CONFIG
# ----------------------------------
st.set_page_config(
    page_title="Enterprise Speech Utility",
    layout="centered"
)

# ----------------------------------
# ENTERPRISE STYLING (🔥 NEW)
# ----------------------------------
st.markdown("""
<style>

.main {
    background-color:#f6f8fb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 800px;
}

h1 {
    font-weight:700;
}

.section-card {
    background-color:white;
    padding:20px;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SESSION STATE FOR RECORDER RESET
# ----------------------------------
if "recorder_key" not in st.session_state:
    st.session_state["recorder_key"] = 0

if "recorded_audio" not in st.session_state:
    st.session_state["recorded_audio"] = None


# ----------------------------------
# HEADER
# ----------------------------------
st.title("🎤 Enterprise Speech-to-Text Utility")
st.caption("Secure AI Transcription • Powered by Azure OpenAI")


# ==================================
# 🎧 ENTERPRISE AUDIO UPLOAD CARD
# ==================================
st.markdown('<div class="section-card">', unsafe_allow_html=True)

st.subheader("🎧 Upload Audio File")

audio_file = st.file_uploader(
    "Drag & Drop or Browse",
    type=["wav", "mp3", "m4a"]
)

st.markdown('</div>', unsafe_allow_html=True)


# ==================================
# 🎙️ LIVE RECORDING CARD
# ==================================
st.markdown('<div class="section-card">', unsafe_allow_html=True)

st.subheader("🎙️ Live Voice Recording")

recorded_audio = audio_recorder(
    text="Click to Record",
    recording_color="#e74c3c",
    neutral_color="#6aa36f",
    icon_name="microphone",
    icon_size="2x",
    key=f"recorder_{st.session_state['recorder_key']}"
)

if recorded_audio:
    st.session_state["recorded_audio"] = recorded_audio
    st.success("Live recording captured ✅")


# 🔥 ENTERPRISE REMOVE BUTTON
if st.session_state["recorded_audio"]:

    if st.button("🗑 Remove Recording & Re-Record"):

        st.session_state["recorder_key"] += 1
        st.session_state["recorded_audio"] = None
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)


# ----------------------------------
# SAVE AUDIO FUNCTION
# ----------------------------------
def save_audio_bytes(audio_bytes, filename):
    os.makedirs("data", exist_ok=True)
    file_path = f"data/{filename}"
    with open(file_path, "wb") as f:
        f.write(audio_bytes)
    return file_path


# ----------------------------------
# DETERMINE FILE PATH
# ----------------------------------
file_path = None

if audio_file:
    file_path = save_audio_bytes(audio_file.read(), audio_file.name)
    st.info(f"Uploaded File: {audio_file.name}")

elif st.session_state["recorded_audio"]:
    file_path = save_audio_bytes(
        st.session_state["recorded_audio"],
        "live_recording.wav"
    )


# ==================================
# 🚀 TRANSCRIBE CARD
# ==================================
if file_path:

    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    if st.button("🚀 Transcribe Audio"):

        with st.spinner("Analyzing audio using Azure AI..."):

            transcript = transcribe_audio(file_path)

        if transcript is None:
            st.error("❌ Azure transcription failed.")
            st.stop()

        # VALIDATION
        if validate_transcript(transcript):

            st.success("Transcript Generated Successfully ✅")

            st.text_area("Transcript", transcript, height=220)

            # ----------------------------------
            # ENTERPRISE CONFIDENCE PANEL
            # ----------------------------------
            score = transcript_confidence(transcript)

            st.subheader("Confidence Score")

            st.progress(score / 100)

            if score >= 80:
                st.success(f"🟢 High Confidence — {score}%")
            elif score >= 50:
                st.warning(f"🟡 Medium Confidence — {score}%")
            else:
                st.error(f"🔴 Low Confidence — {score}%")

        else:
            st.error("❌ Transcript failed validation.")

    st.markdown('</div>', unsafe_allow_html=True)
