class HybridSearchService:
    def merge(self, vector_results: list[dict]) -> list[dict]:
        deduped: dict[str, dict] = {}
        for item in vector_results:
            existing = deduped.get(item['chunk_id'])
            if existing is None or item['score'] > existing['score']:
                deduped[item['chunk_id']] = item
        return sorted(deduped.values(), key=lambda entry: entry['score'], reverse=True)
