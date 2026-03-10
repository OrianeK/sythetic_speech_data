import modal
import os
import requests

app = modal.App("customvoice-tts")

image = (
    modal.Image.debian_slim()
    .pip_install("requests")
)

@app.function(
    image=image,
    secrets=[modal.Secret.from_name("elevenlabs-secret")]
)
def generate_speech(text: str):
    ELEVENLABS_API_KEY = os.environ["ELEVENLABS_API_KEY"]

    VOICE_ID = "l4Coq6695JDX9xtLqXDE"

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }

    response = requests.post(url, headers=headers, json=data)

    return response.content