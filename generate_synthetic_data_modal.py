import os
import json
from dotenv import load_dotenv
from openai import OpenAI
import modal

# Import the Modal app
import modal_app

# Load OpenAI locally
load_dotenv()
client = OpenAI()

texts = [
    # Core slang
    "skibidi",
    "DHAETS KAYNAH KREY ZIY BROW",
    "gyatt",
    "fanum tax",
    "delulu",
    "sigma male",
    "no cap",
    "mid",
    "sus",
    "bussin",

    # Phoneme stress tests
    "hyper",
    "charisma",
    "algorithm",
    "aesthetic",
    "TikTok",

    # Multi syllable slang
    "Ohio final boss",
    "grimace shake",
    "NPC behavior"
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


def main():
    os.makedirs("audio", exist_ok=True)
    database = []

    # 🔥 THIS IS THE KEY LINE
    with modal_app.app.run():

        for i, text in enumerate(texts, start=1):
            ipa = text_to_ipa(text)

            audio = modal_app.generate_speech.remote(text)

            audio_file = f"audio/{i}.wav"

            with open(audio_file, "wb") as f:
                f.write(audio)

            database.append({
                "text": text,
                "ipa": ipa,
                "audio": audio_file,
                "rating": ""
            })

    with open("data2.json", "w") as f:
        json.dump(database, f, indent=2)

    print("Done. Database created.")


if __name__ == "__main__":
    main()