import fitz  # PyMuPDF
import re
from typing import List, Dict

class EbookExtractor:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.doc = fitz.open(file_path)

    def get_metadata(self) -> Dict:
        return self.doc.metadata

    def extract_clean_text(self) -> List[str]:
        """
        Extracts text while filtering out likely headers/footers
        using coordinate analysis (basic heuristic for valid content area).
        """
        full_text = []
        
        for page in self.doc:
            # Get page dimensions
            rect = page.rect
            height = rect.height
            
            # Define simple "safe area" (ignore top 5% and bottom 5% for headers/footers)
            # A more advanced version would use 'unstructured' library here.
            clip_rect = fitz.Rect(0, height * 0.05, rect.width, height * 0.95)
            
            # Extract text only from the safe area
            text = page.get_text("text", clip=clip_rect)
            
            # Basic cleanup
            text = self._clean_text_block(text)
            if text:
                full_text.append(text)
                
        return full_text

    def _clean_text_block(self, text: str) -> str:
        # Remove cid errors and excessive whitespace
        text = re.sub(r'\(cid:\d+\)', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def close(self):
        self.doc.close()
