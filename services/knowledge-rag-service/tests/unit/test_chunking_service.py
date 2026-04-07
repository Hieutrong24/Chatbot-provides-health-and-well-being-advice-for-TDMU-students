from app.services.chunking_service import ChunkingService


def test_chunking_service_splits_text():
    service = ChunkingService()
    chunks = service.chunk_text('a' * 50, chunk_size=20, chunk_overlap=5)
    assert len(chunks) == 3
    assert chunks[0]['chunk_index'] == 0
