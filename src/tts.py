import soundfile as sf
import numpy as np
from kokoro_onnx import Kokoro
import os

class TTSEngine:
    def __init__(self, model_path="models/kokoro.onnx", voices_path="models/voices.json"):
        # Placeholder for actual model initialization
        # In a real run, we would download the model if missing
        self.model_path = model_path
        self.voices_path = voices_path
        self.kokoro = None # Delay init until needed

    def load_model(self):
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model not found at {self.model_path}. Please download Kokoro ONNX weights.")
        self.kokoro = Kokoro(self.model_path, self.voices_path)

    def generate_audio(self, text: str, voice: str = "af_sarah", speed: float = 1.0) -> str:
        """
        Generates audio for a text chunk and saves it to a temporary file.
        Returns the path to the generated file.
        """
        if not self.kokoro:
            self.load_model()

        # Generate audio (returns numpy array, sample_rate)
        audio, sample_rate = self.kokoro.create(
            text, voice=voice, speed=speed, lang="en-us"
        )

        output_path = "temp_chunk.wav"
        sf.write(output_path, audio, sample_rate)
        return output_path
