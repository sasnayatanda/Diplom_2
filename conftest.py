import pytest
import requests

BASE_URL = 'https://stellarburgers.nomoreparties.site'

@pytest.fixture(scope='session')
def base_url():
    return BASE_URL

@pytest.fixture(scope="session", autouse=True)
def prepare_test_data(base_url):
    """Подготавливаем тестовые данные перед всеми тестами"""
    test_user = {
        "email": "test-order-user@example.com",
        "password": "password123",
        "name": "Test Order User"
    }
    
    response = requests.post(f'{base_url}/api/auth/register', json=test_user)
    
    # Если пользователь уже существует, ничего не делаем
    if response.status_code == 403 and "already exists" in response.json().get('message', ''):
        return
    
