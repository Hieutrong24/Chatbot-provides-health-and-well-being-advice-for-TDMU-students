def test_indexing_flow(client):
    collection_response = client.post('/api/v1/collections', json={'name': 'Wellbeing', 'slug': 'wellbeing', 'description': 'docs'})
    assert collection_response.status_code == 201
    collection_id = collection_response.json()['id']

    document_response = client.post(
        '/api/v1/documents',
        json={
            'collection_id': collection_id,
            'title': 'Ngu ngon',
            'content': 'Ngu du giac giup sinh vien giam stress va tap trung tot hon.',
            'mime_type': 'text/plain',
            'source_kind': 'manual',
            'source_uri': 'seed://sleep',
        },
    )
    assert document_response.status_code == 201
    document_id = document_response.json()['id']

    index_response = client.post('/api/v1/indexing', json={'document_id': document_id, 'chunk_size': 25, 'chunk_overlap': 5})
    assert index_response.status_code == 200
    payload = index_response.json()
    assert payload['document_id'] == document_id
    assert payload['processed_chunks'] >= 1


def test_duplicate_document_returns_conflict(client):
    collection_response = client.post('/api/v1/collections', json={'name': 'Duplicate', 'slug': 'duplicate', 'description': 'docs'})
    collection_id = collection_response.json()['id']

    payload = {
        'collection_id': collection_id,
        'title': 'Tai lieu',
        'content': 'Noi dung lap lai',
        'mime_type': 'text/plain',
        'source_kind': 'manual',
        'source_uri': 'seed://duplicate',
    }

    first = client.post('/api/v1/documents', json=payload)
    second = client.post('/api/v1/documents', json=payload)

    assert first.status_code == 201
    assert second.status_code == 409
    assert second.json()['code'] == 'document_duplicate'


def test_get_missing_job_returns_not_found(client):
    response = client.get('/api/v1/indexing/unknown-job-id')
    assert response.status_code == 404
    assert response.json()['code'] == 'indexing_job_not_found'
