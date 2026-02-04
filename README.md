# Ebook2Audiobook Next-Gen (2025 Edition)

This is a modernized rewrite of the Ebook2Audiobook project, designed for:
1.  **Smarter Parsing**: Uses `PyMuPDF` coordinate analysis to skip headers/footers.
2.  **Better Voices**: Uses `Kokoro-ONNX` (82M params) for SOTA speed and quality.
3.  **Studio Mastering**: Uses `Pedalboard` (Spotify) to compress/limit audio for professional loudness.

## 🚀 Setup

1.  **Create venv**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

2.  **Install Requirements**:
    ```bash
    pip install -r requirements.txt
    python -m spacy download en_core_web_sm
    ```

3.  **Download Models**:
    *   Create a folder named `models`.
    *   Download `kokoro-v0_19.onnx` and place it in `models/kokoro.onnx`.
    *   Download `voices.json` and place it in `models/voices.json`.
    *   *(You can find these on the Kokoro-82M HuggingFace page)*

4.  **Run**:
    ```bash
    python app.py
    ```

## 📂 Structure

*   `src/extractor.py`: Handles PDF parsing and cleaning.
*   `src/tts.py`: Handles audio generation.
*   `src/mastering.py`: Handles audio post-processing.
