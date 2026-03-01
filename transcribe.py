import whisper

print("Loading model...")
model = whisper.load_model("medium")

print("Transcribing...")

result = model.transcribe(
    "audio.wav",
    language="en",
    beam_size=5,
    best_of=5
)

print("\nRecognized Text:")
print(result["text"])
