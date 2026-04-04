import streamlit as st
import os
from PIL import Image
import speech_recognition as sr
import tempfile

# -------------------- TITLE --------------------
st.set_page_config(page_title="Audio to Sign Language", layout="centered")

st.title("🔊 Audio to Sign Language Translator")
st.write("Speak using your microphone and see sign language output.")

# -------------------- AUDIO INPUT --------------------
audio_bytes = st.audio_input("🎤 Speak now")

# -------------------- FUNCTION: SPEECH TO TEXT --------------------
def speech_to_text(audio_file):
    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)
        return text

    except sr.UnknownValueError:
        return "❌ Could not understand audio"

    except sr.RequestError:
        return "❌ API unavailable"

    except Exception as e:
        return f"❌ Error: {str(e)}"


# -------------------- PROCESS AUDIO --------------------
if audio_bytes:
    st.audio(audio_bytes)

    # Save temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
        f.write(audio_bytes.getvalue())
        temp_audio_path = f.name

    # Convert speech to text
    text = speech_to_text(temp_audio_path)

    st.subheader("📝 Recognized Text:")
    st.write(text)

    # -------------------- SIGN LANGUAGE OUTPUT --------------------
    if text and "❌" not in text:
        st.subheader("🤟 Sign Language Output:")

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))

        # Keep only alphabets
        chars = [c for c in text.lower() if c.isalpha()]

        if not chars:
            st.warning("No valid alphabets found!")
        else:
            row_size = 5  # images per row

            for i in range(0, len(chars), row_size):
                row_chars = chars[i:i + row_size]
                cols = st.columns(len(row_chars))

                for j, char in enumerate(row_chars):
                    img_path = os.path.join(BASE_DIR, "sign", f"{char}.jpg")

                    if os.path.exists(img_path):
                        image = Image.open(img_path)
                        cols[j].image(image, width=120, caption=char.upper())
                    else:
                        cols[j].error(f"{char} ❌ Image not found")