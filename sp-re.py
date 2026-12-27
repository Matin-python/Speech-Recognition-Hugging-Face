import numpy as np
import soundfile as sf
import librosa
import torch

from transformers import pipeline

# --------------------------------------------------
# 1. Load audio
# --------------------------------------------------

audio, sample_rate = sf.read("sample.wav")

print("Original sample rate:", sample_rate)
print("Original shape:", audio.shape)

# --------------------------------------------------
# 2. Convert stereo to mono
# --------------------------------------------------

if audio.ndim == 2:
    audio = np.mean(audio, axis=1)

# --------------------------------------------------
# 3. Resample audio to 16 kHz
# --------------------------------------------------

target_sample_rate = 16000

if sample_rate != target_sample_rate:
    audio = librosa.resample(
        audio,
        orig_sr=sample_rate,
        target_sr=target_sample_rate
    )

sample_rate = target_sample_rate

print("Processed sample rate:", sample_rate)
print("Processed shape:", audio.shape)

# --------------------------------------------------
# 4. Load Whisper
# --------------------------------------------------

print("\nLoading Whisper Small...")

pipe = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-small",
    device="cpu"
)

print("Model loaded successfully!")

# --------------------------------------------------
# 5. Transcribe
# --------------------------------------------------

result = pipe(
    {
        "raw": audio.astype("float32"),
        "sampling_rate": 16000
    },
    generate_kwargs={
        "language": "fa",
        "task": "transcribe",
        "num_beams": 5,
        "temperature": 0.0
    }
)

print("\nTranscription:")
print(result["text"])

