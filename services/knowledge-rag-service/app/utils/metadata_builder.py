def build_chunk_metadata(*, document_id: str, chunk_index: int, title: str, collection_slug: str) -> dict:
    return {
        'document_id': document_id,
        'chunk_index': chunk_index,
        'title': title,
        'collection_slug': collection_slug,
    }
