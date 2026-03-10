import modal

app = modal.App("custom-tts")

image = (
    modal.Image.debian_slim()
    .pip_install(
        "torch",
        "transformers",
        "soundfile"
    )
)

@app.function(image=image)
@modal.web_endpoint(method="POST")
def generate_audio(request: dict):
    from transformers import pipeline
    import soundfile as sf
    import io

    text = request["text"]

    tts = pipeline("text-to-speech", model="Qwen/Qwen3-TTS-1.7B")

    audio = tts(text)

    buffer = io.BytesIO()
    sf.write(buffer, audio["audio"], audio["sampling_rate"], format="WAV")
    buffer.seek(0)

    return buffer.read()