def test_consent_api_flow(client):
    response = client.post('/api/v1/consent', json={
        'pseudonym_id': 'student001',
        'accepted': True,
        'scope': 'chat,mood'
    })
    assert response.status_code == 200
    data = response.json()
    assert data['accepted'] is True

    get_response = client.get('/api/v1/consent/student001')
    assert get_response.status_code == 200
    assert get_response.json()['pseudonym_id'] == 'student001'
