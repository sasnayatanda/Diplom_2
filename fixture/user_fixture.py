import random
import string
import requests
import pytest
import uuid
import logging
from conftest import BASE_URL

logger = logging.getLogger(__name__)

@pytest.fixture(scope="module")
def registered_user():
    """Регистрация временного пользователя"""
    unique_id = ''.join(random.choice(string.ascii_letters) for _ in range(10))
    payload = {
        "email": f"{unique_id}@example.com",
        "password": "securepass123",
        "name": "Temporary Tester"
    }
    register_resp = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    if register_resp.status_code != 200:
        raise Exception(f"Failed to create temporary user: {register_resp.text}")
    else:
        user_data = register_resp.json()["user"]
        logger.info(f"Created temp user: {user_data['email']} (ID: {user_data['_id']})")
        yield user_data
        # Удаляем пользователя после завершения модуля тестов
        delete_resp = requests.delete(f"{BASE_URL}/api/auth/user", headers={"Authorization": f"Bearer {user_data['accessToken']}"})
        if delete_resp.status_code != 200:
            logger.warning(f"Failed to clean up temp user ({delete_resp.text}).")
    
@pytest.fixture(scope='function')
def temp_user():
    unique_email = f'temp_user_{uuid.uuid4()}@example.com'
    register_response = requests.post(f'{BASE_URL}/api/auth/register', json={
        "email": unique_email,
        "password": "temp_password",
        "name": "Temp User"
    })
    if register_response.status_code != 200:
        raise Exception("Failed to create temporary user.")
    yield register_response.json()["user"], register_response.json()["accessToken"]
    # Удаляем временный аккаунт после окончания теста
    delete_response = requests.delete(f'{BASE_URL}/api/auth/user', headers={'Authorization': f'Bearer {register_response.json()["accessToken"]}'})
    if delete_response.status_code != 200:
        logger.warning("Failed to clean up temporary user.")