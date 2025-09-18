import pytest
import requests
import random

class TestCreateUser:
    
    @pytest.fixture(autouse=True)
    def setup(self, base_url):
        self.base_url = base_url
        self.existing_email = "existing-user@example.com"
        
        # Предварительно создаем пользователя для теста на существующего пользователя
        try:
            requests.post(f'{base_url}/api/auth/register', json={
                "email": self.existing_email,
                "password": "password123",
                "name": "Existing User"
            })
        except:
            pass  # Если пользователь уже существует, продолжаем
    
    def test_create_unique_user(self):
        """Тест создания уникального пользователя"""
        unique_email = f'unique_{random.randint(100000, 999999)}@example.com'
        
        response = requests.post(f'{self.base_url}/api/auth/register', json={
            "email": unique_email,
            "password": "password123",
            "name": "Unique User"
        })
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'user' in response.json()
        assert 'accessToken' in response.json()
    
    def test_create_existing_user(self):
        """Тест создания уже существующего пользователя"""
        response = requests.post(f'{self.base_url}/api/auth/register', json={
            "email": self.existing_email,
            "password": "password123",
            "name": "Existing User"
        })
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == 'User already exists'
    
    def test_create_user_missing_field(self):
        """Тест создания пользователя с пропущенным обязательным полем"""
        response = requests.post(f'{self.base_url}/api/auth/register', json={
            "email": "missing-field@example.com",
            "password": "",  # Пустой пароль
            "name": "Test User"
        })
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'required fields' in response.json()['message']