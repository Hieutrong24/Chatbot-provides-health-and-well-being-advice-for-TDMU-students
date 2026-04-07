class CitationService:
    def build(self, item: dict) -> dict:
        return {
            'document_id': item['document_id'],
            'document_title': item['document_title'],
            'chunk_id': item['chunk_id'],
            'chunk_index': item['chunk_index'],
            'score': item['score'],
            'source_uri': item.get('source_uri'),
        }
