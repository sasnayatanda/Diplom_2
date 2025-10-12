import pytest
import requests
import allure
from conftest import BASE_URL
from data.test_data import LOGIN_USER

class TestLoginUser:
    
    @allure.title("Тест входа под существующим пользователем")
    def test_login_existing_user(self):
        """Тест входа под существующим пользователем"""
        login_data = {
            "email": LOGIN_USER["email"],
            "password": LOGIN_USER["password"]
        }
        
        login_response = requests.post(f'{BASE_URL}/api/auth/login', json=login_data)
        
        assert login_response.status_code == 200
        assert login_response.json()['success'] is True
        assert 'accessToken' in login_response.json()
        assert 'refreshToken' in login_response.json()
        assert 'user' in login_response.json()
        
        # Проверяем структуру пользователя в ответе
        user_data = login_response.json()['user']
        assert 'email' in user_data
        assert 'name' in user_data
        assert user_data['email'] == LOGIN_USER["email"]
        assert user_data['name'] == LOGIN_USER["name"]
    
    @allure.title("Тест входа с неверными учетными данными")
    def test_login_invalid_credentials(self):
        """Тест входа с неверными учетными данными"""
        invalid_data = {
            "email": "invalid@example.com",
            "password": "wrong_password"
        }
        
        invalid_response = requests.post(f'{BASE_URL}/api/auth/login', json=invalid_data)
        
        assert invalid_response.status_code == 401
        assert invalid_response.json()['success'] is False
        assert 'message' in invalid_response.json()
        assert 'email or password are incorrect' in invalid_response.json()['message']