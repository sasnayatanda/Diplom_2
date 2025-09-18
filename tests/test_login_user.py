import pytest
import requests

class TestLoginUser:
    
    @pytest.fixture(autouse=True)
    def setup(self, base_url):
        self.base_url = base_url
        # Создаем тестового пользователя для логина
        self.test_email = "test-login@example.com"
        self.test_password = "password123"
        
        try:
            requests.post(f'{base_url}/api/auth/register', json={
                "email": self.test_email,
                "password": self.test_password,
                "name": "Test Login User"
            })
        except:
            pass  # Если пользователь уже существует, продолжаем
    
    def test_login_existing_user(self):
        """Тест входа под существующим пользователем"""
        login_data = {
            "email": self.test_email,
            "password": self.test_password
        }
        
        login_response = requests.post(f'{self.base_url}/api/auth/login', json=login_data)
        
        assert login_response.status_code == 200
        assert login_response.json()['success'] is True
        assert 'accessToken' in login_response.json()
        assert 'refreshToken' in login_response.json()
        assert 'user' in login_response.json()
    
    def test_login_invalid_credentials(self):
        """Тест входа с неверными учетными данными"""
        invalid_data = {
            "email": "invalid@example.com",
            "password": "wrong_password"
        }
        
        invalid_response = requests.post(f'{self.base_url}/api/auth/login', json=invalid_data)
        
        assert invalid_response.status_code == 401
        assert invalid_response.json()['success'] is False
        assert 'email or password are incorrect' in invalid_response.json()['message']