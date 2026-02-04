import gradio as gr
import os
import shutil
from src.extractor import EbookExtractor
from src.tts import TTSEngine
from src.mastering import AudioMastering

# Define paths
OUTPUT_DIR = "audiobooks"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def convert_ebook(file, voice, speed):
    """
    Main pipeline function
    """
    if file is None:
        return "Please upload an file.", None

    # Step 1: Extract Text
    status = "Step 1/3: Extracting text..."
    yield status, None
    
    try:
        extractor = EbookExtractor(file.name)
        text_chunks = extractor.extract_clean_text()
        extractor.close()
        full_text = " ".join(text_chunks)
        
        # Preview extracted text for debugging
        print(f"Extracted {len(full_text)} characters.")
    except Exception as e:
        return f"Extraction Error: {str(e)}", None

    # Step 2: Synthesis (Mock logic for now as we need models)
    status = "Step 2/3: Synthesizing Audio (Check console for progress)..."
    yield status, None
    
    # Check for model existence
    if not os.path.exists("models/kokoro.onnx"):
        return "Error: Kokoro model not found. Please download it to 'models/kokoro.onnx' first.", None

    tts = TTSEngine()
    
    # Simplification: Just synthesizing the first 500 chars for demo
    # In production, loop through chunks
    temp_wav = tts.generate_audio(full_text[:500], voice=voice, speed=speed)
    
    # Step 3: Mastering
    status = "Step 3/3: Mastering Audio..."
    yield status, None
    
    output_filename = os.path.basename(file.name).replace(".pdf", ".wav")
    final_path = os.path.join(OUTPUT_DIR, output_filename)
    
    master = AudioMastering()
    master.process_file(temp_wav, final_path)
    
    yield "Conversion Complete!", final_path

# --- UI Layout ---
with gr.Blocks(title="Ebook2Audiobook Next-Gen (2025)") as demo:
    gr.Markdown("# 🎧 Ebook2Audiobook Next-Gen (2025)")
    gr.Markdown("Transform PDFs into Studio-Quality Audiobooks using Kokoro TTS & Pedalboard.")
    
    with gr.Row():
        with gr.Column():
            file_input = gr.File(label="Upload PDF Ebook", file_types=[".pdf"])
            voice_select = gr.Dropdown(choices=["af_sarah", "am_michael"], value="af_sarah", label="Voice Selection")
            speed_slider = gr.Slider(minimum=0.5, maximum=2.0, value=1.0, label="Reading Speed")
            convert_btn = gr.Button("Convert to Audiobook", variant="primary")
        
        with gr.Column():
            status_output = gr.Textbox(label="Status")
            audio_output = gr.Audio(label="Output Audiobook")

    convert_btn.click(
        fn=convert_ebook,
        inputs=[file_input, voice_select, speed_slider],
        outputs=[status_output, audio_output]
    )

if __name__ == "__main__":
    demo.launch()
