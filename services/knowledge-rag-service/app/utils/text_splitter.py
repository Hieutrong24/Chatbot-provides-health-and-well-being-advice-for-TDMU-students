from dataclasses import dataclass


@dataclass
class TextChunk:
    chunk_index: int
    content: str


class SimpleTextSplitter:
    def split(self, text: str, chunk_size: int, chunk_overlap: int) -> list[TextChunk]:
        text = text.strip()
        if not text:
            return []
        if chunk_overlap >= chunk_size:
            raise ValueError('chunk_overlap must be smaller than chunk_size')
        chunks: list[TextChunk] = []
        start = 0
        index = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(TextChunk(chunk_index=index, content=chunk))
                index += 1
            if end >= len(text):
                break
            start = max(end - chunk_overlap, 0)
        return chunks
