import os
from typing import Literal
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# The HF_HOME environment variable configures the local storage location for the Hugging Face library
os.environ['HF_HOME'] = '.'

from faster_whisper import WhisperModel

# Get model configuration from environment variables with fallbacks
model_size: Literal["tiny", "base", "small", "medium", "large-v1", "large-v2", "large-v3", "large", "distil-small", "distil-medium", "distil-large"] = os.getenv('WHISPER_MODEL_SIZE', 'tiny')
device: Literal["cpu", "cuda", "auto"] = os.getenv('DEVICE', 'cpu')  # 🔥 corregido (antes decía DEVICE_TYPE)

# Elegir compute_type dependiendo del dispositivo
if device == "cpu":
    compute_type: Literal["int8", "float16", "default"] = "int8"
else:
    compute_type: Literal["int8", "float16", "default"] = "default"

print(f"Downloading Whisper model with configuration:")
print(f"Model Size: {model_size}")
print(f"Device: {device}")
print(f"Compute Type: {compute_type}")

model = WhisperModel(model_size, device=device, compute_type=compute_type)

print(f"\n✅ Successfully downloaded {model_size} model for {device} device.")
