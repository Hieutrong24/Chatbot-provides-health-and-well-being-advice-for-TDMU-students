def test_retrieval_flow(client):
    collection_response = client.post('/api/v1/collections', json={'name': 'Mental', 'slug': 'mental', 'description': 'docs'})
    collection_id = collection_response.json()['id']
    document_response = client.post(
        '/api/v1/documents',
        json={
            'collection_id': collection_id,
            'title': 'Stress mua thi',
            'content': 'Stress mua thi co the giam bang cach ngu som, tho sau va lap ke hoach hoc tap hop ly.',
            'mime_type': 'text/plain',
            'source_kind': 'manual',
            'source_uri': 'seed://stress',
        },
    )
    document_id = document_response.json()['id']
    client.post('/api/v1/indexing', json={'document_id': document_id, 'chunk_size': 40, 'chunk_overlap': 10})

    retrieval_response = client.post('/api/v1/retrieval', json={'query': 'stress', 'collection_slug': 'mental', 'top_k': 3})
    assert retrieval_response.status_code == 200
    payload = retrieval_response.json()
    assert payload['query'] == 'stress'
    assert len(payload['results']) >= 1
