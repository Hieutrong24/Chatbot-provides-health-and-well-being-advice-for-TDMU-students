from app.providers.reranker.base import RerankerProvider


class LocalRerankerProvider(RerankerProvider):
    def rerank(self, query: str, items: list[dict]) -> list[dict]:
        query_terms = {term for term in query.lower().split() if term}
        ranked = []
        for item in items:
            content = item['content'].lower()
            overlap = sum(1 for term in query_terms if term in content)
            score = float(item.get('score', 0.0)) + float(overlap)
            ranked.append({**item, 'score': score})
        return sorted(ranked, key=lambda entry: entry['score'], reverse=True)
