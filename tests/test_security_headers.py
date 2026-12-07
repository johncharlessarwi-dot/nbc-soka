from fastapi.testclient import TestClient
from api.app import create_app


def test_api_security_headers_on_public_health(tmp_path):
    client = TestClient(create_app(data_dir=tmp_path))
    response = client.get('/health')
    assert response.headers['x-content-type-options'] == 'nosniff'
    assert response.headers['referrer-policy'] == 'no-referrer'


def test_content_security_policy_blocks_unneeded_capabilities(tmp_path):
    client = TestClient(create_app(data_dir=tmp_path))
    response = client.get('/')
    policy = response.headers['content-security-policy']
    assert "default-src 'none'" in policy
    assert "frame-ancestors 'none'" in policy
    assert "base-uri 'none'" in policy
    assert "form-action 'none'" in policy
