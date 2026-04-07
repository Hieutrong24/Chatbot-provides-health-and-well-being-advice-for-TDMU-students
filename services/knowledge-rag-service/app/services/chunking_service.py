from app.utils.text_splitter import SimpleTextSplitter


class ChunkingService:
    def __init__(self):
        self.splitter = SimpleTextSplitter()

    def chunk_text(self, text: str, chunk_size: int, chunk_overlap: int) -> list[dict]:
        chunks = self.splitter.split(text=text, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        return [{'chunk_index': chunk.chunk_index, 'content': chunk.content} for chunk in chunks]
