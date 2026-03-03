import os
import json
import requests
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# making the folder for audio
os.makedirs("audio", exist_ok=True)

# creating the data base 
database = []

texts = [
    "skibbidy toilet",
    "rizzler",
    "Delulu"
]

def text_to_ipa(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Convert the following text into IPA.

Rules:
- Output IPA symbols ONLY
- Do NOT include explanations
- Do NOT include words
- Do NOT include punctuation except / /

Text: {text}
"""
        }],
        temperature=0
    )
    return response.choices[0].message.content.strip()

def text_to_speech(text, filename):
    url = "https://api.elevenlabs.io/v1/text-to-speech/EXAVITQu4vr4xnSDxMaL"
    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }
    data = {"text": text}
    audio = requests.post(url, headers=headers, json=data).content

    with open(filename, "wb") as f:
        f.write(audio)

for i, text in enumerate(texts, start=1):
    ipa = text_to_ipa(text)
    audio_file = f"audio/{i}.wav"
    text_to_speech(text, audio_file)

    database.append({
        "text": text,
        "ipa": ipa,
        "audio": audio_file
    })

#database
with open("data.json", "w") as f:
    json.dump(database, f, indent=2)

print("Done. Database created.")
