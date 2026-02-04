from pedalboard import Pedalboard, Compressor, Limiter, HighpassFilter
from pedalboard.io import AudioFile
import os

class AudioMastering:
    def __init__(self):
        # Define a professional audiobook mastering chain
        self.board = Pedalboard([
            # Remove low rumble/noise below 80Hz
            HighpassFilter(cutoff_frequency_hz=80),
            
            # Smooth out volume spikes (makes listening comfortable)
            Compressor(threshold_db=-15, ratio=2.5),
            
            # Ensure no clipping (distortion)
            Limiter(threshold_db=-1.0)
        ])

    def process_file(self, input_path: str, output_path: str):
        """
        Reads an audio file, runs it through the effects board, and saves it.
        """
        if not os.path.exists(input_path):
            return

        with AudioFile(input_path) as f:
            audio = f.read(f.frames)
            samplerate = f.samplerate

        # Process audio
        effected_audio = self.board(audio, samplerate)

        # Write output
        with AudioFile(output_path, 'w', samplerate, effected_audio.shape[0]) as f:
            f.write(effected_audio)
