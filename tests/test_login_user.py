import pytest
import requests

class TestLoginUser:
    def test_login_existing_user(base_url):
        login_response = requests.post(f'{base_url}/api/auth/login', json={
            "email": "valid@example.com",
            "password": "password"
        })
        assert login_response.status_code == 200
        assert login_response.json()['success'] is True
        assert 'accessToken' in login_response.json()
        
    def test_login_invalid_credentials(base_url):
        invalid_response = requests.post(f'{base_url}/api/auth/login', json={
            "email": "invalid@example.com",
            "password": "wrong_password"
        })
        assert invalid_response.status_code == 401
        assert not invalid_response.json()['success']
        assert invalid_response.json()['message'] == 'email or password are incorrect'