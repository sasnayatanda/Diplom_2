import pytest
import requests
import random

class TestCreateUser:
    email = f'unique_{random.randint(1, 100000)}@example.com'
    def test_create_unique_user(self, base_url):
        
        response = requests.post(f'{base_url}/api/auth/register', json={
            "email": self.email,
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
        
    def test_create_user_missing_field(base_url):
        response = requests.post(f'{base_url}/api/auth/register', json={
            "email": "missing@example.com",
            "password": ""  # Пропускаем обязательное поле
        })
        assert response.status_code == 403
        assert not response.json()['success']
        assert response.json()['message'] == 'Email, password and name are required fields'
    