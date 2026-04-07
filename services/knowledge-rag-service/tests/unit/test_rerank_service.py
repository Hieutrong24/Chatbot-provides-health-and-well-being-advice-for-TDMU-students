from app.providers.reranker.local_reranker_provider import LocalRerankerProvider
from app.services.rerank_service import RerankService


def test_rerank_service_orders_items():
    service = RerankService(provider=LocalRerankerProvider())
    items = [
        {'chunk_id': '1', 'content': 'ngu ngon va giam stress', 'score': 0.2},
        {'chunk_id': '2', 'content': 'dinh duong co ban', 'score': 0.9},
    ]
    ranked = service.rerank(query='stress', items=items)
    assert ranked[0]['chunk_id'] == '1'
