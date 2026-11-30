from fastapi import FastAPI, Response
from fastapi.testclient import TestClient
from app.core.middleware import CacheHeadersMiddleware


def cache_client():
    app = FastAPI()
    app.add_middleware(CacheHeadersMiddleware)

    @app.get('/public')
    def public():
        return {'value': 1}

    @app.get('/private')
    def private(response: Response):
        response.headers['Cache-Control'] = 'private, no-store'
        response.headers['Vary'] = 'Origin'
        return {'value': 1}

    return TestClient(app)


def test_public_etag_remains_conditional():
    client = cache_client()
    first = client.get('/public')
    assert first.headers['cache-control'].startswith('public')
    assert client.get('/public', headers={'If-None-Match': first.headers['etag']}).status_code == 304


def test_explicit_private_policy_is_preserved_without_authorization_header():
    response = cache_client().get('/private', headers={'If-None-Match': '*'})
    assert response.status_code == 200 and response.json() == {'value': 1}
    assert response.headers['cache-control'] == 'private, no-store'
    assert 'etag' not in response.headers


def test_authenticated_json_is_not_shared_cached_and_keeps_vary():
    client = cache_client()
    response = client.get('/private', headers={'Authorization': 'Bearer test-only'})
    assert response.headers['cache-control'] == 'private, no-store'
    assert {x.strip().lower() for x in response.headers['vary'].split(',')} == {'origin', 'authorization'}
    public_etag = client.get('/public').headers['etag']
    response = client.get('/public', headers={'Authorization': 'Bearer test-only', 'If-None-Match': public_etag})
    assert response.status_code == 200 and 'etag' not in response.headers
