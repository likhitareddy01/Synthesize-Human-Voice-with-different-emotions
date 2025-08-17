from TTS.api import TTS

print("Initializing TTS model...")

# Load the TTS model
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

print("Model loaded successfully!")

# Provide a reference audio (should be a short clip of a voice)
reference_audio_path = "sample_voice.wav"  # Change this to your actual audio file path

# Define output path
output_path = "static/audio/output.wav"

# Generate speech using voice cloning
tts.tts_to_file(
    text="Hello, this is a test!",
    file_path=output_path,
    speaker_wav=reference_audio_path,  # Clone voice from this file
    language="en"
)

print("Audio generated:", output_path)
