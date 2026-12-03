from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf

def split_text(text):
  splitter = RecursiveCharacterTextSplitter(chunk_size = 100, chunk_overlap = 20)
  return splitter.split_text(text)

if __name__ == "__main__":
  pdf_path = Path(__file__).parent / "SAMPLE.PDF" / "Study.pdf"
  chunks = split_text(load_pdf(pdf_path))
  print(len(chunks))
  print(chunks[0])