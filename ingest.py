from pathlib import Path
import re

DOCUMENTS_DIR = Path("documents")
CHUNK_SIZE = 350
OVERLAP = 75


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=OVERLAP):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        # Avoid cutting a word in half
        if end < len(text):
            while end > start and text[end] != " ":
                end -= 1

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = max(0, end - overlap)

    return chunks


def load_documents():
    all_chunks = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        raw_text = file_path.read_text(encoding="utf-8")
        cleaned = clean_text(raw_text)
        chunks = chunk_text(cleaned)

        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "text": chunk,
                "source": file_path.name,
                "chunk_id": i
            })

    return all_chunks


if __name__ == "__main__":
    chunks = load_documents()

    print(f"Loaded {len(chunks)} chunks\n")

    for chunk in chunks[:5]:
        print("=" * 80)
        print(f"Source: {chunk['source']} | Chunk: {chunk['chunk_id']}")
        print(chunk["text"])
        print()