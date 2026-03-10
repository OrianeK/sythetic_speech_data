import os
import json
from dotenv import load_dotenv
from openai import OpenAI
import modal

import modal_app

load_dotenv()
client = OpenAI()

texts = [
    # Core slang
    "skibidi",
    "HUHLOW WERLD",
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


def text_to_phonetic(text):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Convert the following text into pronunciation spelling
optimized for a neural TTS model.

Rules:
- Keep spelling similar to the original word
- Only modify letters if needed for pronunciation
- Use only alphabet letters
- No IPA
- No punctuation
- No explanations

Example style:
hello → HHEYLOW
world → WERLD
crazy → CRAZY
kinda → KINDA

Text: {text}
"""
        }],
        temperature=0
    )

    return response.choices[0].message.content.strip()


def main():
    os.makedirs("audio", exist_ok=True)
    database = []

    with modal_app.app.run():

        for i, text in enumerate(texts, start=1):

            phonetic = text_to_phonetic(text)

            audio = modal_app.generate_speech.remote(phonetic)

            audio_file = f"audio/{i}.wav"

            with open(audio_file, "wb") as f:
                f.write(audio)

            database.append({
                "text": text,
                "phonetic": phonetic,
                "audio": audio_file,
                "rating": ""
            })

    with open("data3.json", "w") as f:
        json.dump(database, f, indent=2)

    print("Done. Database created.")


if __name__ == "__main__":
    main()