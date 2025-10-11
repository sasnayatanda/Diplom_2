import pytest
import requests
import random
import allure
from conftest import BASE_URL
from data.test_data import EXISTING_USER

class TestCreateUser:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.base_url = BASE_URL
        self.existing_email = EXISTING_USER["email"]
        
        try:
            requests.post(f'{BASE_URL}/api/auth/register', json=EXISTING_USER)
        except:
            pass
    
    @allure.title("Тест создания уникального пользователя")
    def test_create_unique_user(self):
        """Тест создания уникального пользователя"""
        unique_email = f'unique_{random.randint(100000, 999999)}@example.com'
        user_name = "Unique User"
        
        response = requests.post(f'{BASE_URL}/api/auth/register', json={
            "email": unique_email,
            "password": "password123",
            "name": user_name
        })
        
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'user' in response.json()
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()
        
        # Проверяем структуру пользователя в ответе
        user_data = response.json()['user']
        assert 'email' in user_data
        assert 'name' in user_data
        assert '_id' in user_data
        assert user_data['email'] == unique_email
        assert user_data['name'] == user_name
    
    @allure.title("Тест создания уже существующего пользователя")
    def test_create_existing_user(self):
        """Тест создания уже существующего пользователя"""
        response = requests.post(f'{BASE_URL}/api/auth/register', json=EXISTING_USER)
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'message' in response.json()
        assert response.json()['message'] == 'User already exists'

    @allure.title("Тест создания пользователя с невалидными данными")
    @pytest.mark.parametrize("test_data,expected_message", [
        (
            {"email": "", "password": "password123", "name": "Test User"},
            "required fields"
        ),
        (
            {"email": "test@example.com", "password": "", "name": "Test User"},
            "required fields"
        ),
        (
            {"email": "test@example.com", "password": "password123", "name": ""},
            "required fields"
        ),
        (
            {"email": "invalid-email", "password": "password123", "name": "Test User"},
            "valid email"
        ),
        (
            {"email": "test@example.com", "password": "123", "name": "Test User"},
            "password"
        )
    ])
    def test_create_user_invalid_data(self, test_data, expected_message):
        """Параметризованный тест создания пользователя с невалидными данными"""
        response = requests.post(f'{BASE_URL}/api/auth/register', json=test_data)
        
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'message' in response.json()
        assert expected_message in response.json()['message'].lower()