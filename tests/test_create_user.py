import pytest
import requests
import random

class TestCreateUser:
    def test_create_unique_user(base_url):
        response = requests.post(f'{base_url}/api/auth/register', json={
            "email": f'test-{random.randint(1, 1000)}@example.com',
            "password": "password",
            "name": "Unique User"
        })
        assert response.status_code == 200
        assert response.json()['success'] is True
        
    def test_create_existing_user(base_url):
        existing_email = 'existing@example.com'  # Предположим, этот адрес уже занят
        response = requests.post(f'{base_url}/api/auth/register', json={
            "email": existing_email,
            "password": "password",
            "name": "Existing User"
        })
        assert response.status_code == 403
        assert not response.json()['success']
        assert response.json()['message'] == 'User already exists'
        
    