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
