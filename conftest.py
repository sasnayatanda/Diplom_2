import pytest
import requests
from data.test_data import TEST_USER

BASE_URL = 'https://stellarburgers.nomoreparties.site'

@pytest.fixture(scope="session", autouse=True)
def prepare_test_data():
    """Подготавливаем тестовые данные перед всеми тестами"""
    response = requests.post(f'{BASE_URL}/api/auth/register', json=TEST_USER)
    
    # Если пользователь уже существует, ничего не делаем
    if response.status_code == 403 and "already exists" in response.json().get('message', ''):
        return

@pytest.fixture
def auth_token():
    """Фикстура для получения токена авторизации"""
    login_data = {
        "email": TEST_USER["email"],
        "password": TEST_USER["password"]
    }
    response = requests.post(f'{BASE_URL}/api/auth/login', json=login_data)
    
    if response.status_code == 200:
        return response.json()['accessToken']
    else:
        pytest.skip("Не удалось авторизоваться")