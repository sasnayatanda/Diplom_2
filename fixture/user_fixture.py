import random
import string
import requests
import pytest


@pytest.fixture(scope="module")
def registered_user(base_url):
    """Регистрация временного пользователя"""
    unique_id = ''.join(random.choice(string.ascii_letters) for _ in range(10))
    payload = {
        "email": f"{unique_id}@example.com",
        "password": "securepass123",
        "name": "Temporary Tester"
    }
    register_resp = requests.post(f"{base_url}/api/auth/register", json=payload)
    if register_resp.status_code != 200:
        raise Exception(f"Failed to create temporary user: {register_resp.text}")
    else:
        user_data = register_resp.json()["user"]
        print(f"Created temp user: {user_data['email']} (ID: {user_data['_id']})")
        yield user_data
        # Удаляем пользователя после завершения модуля тестов
        delete_resp = requests.delete(f"{base_url}/api/auth/user", headers={"Authorization": f"Bearer {user_data['accessToken']}"})
        if delete_resp.status_code != 200:
            print(f"WARNING: Failed to clean up temp user ({delete_resp.text}).")
            
# Фикстура для предоставления настоящих данных пользователя
@pytest.fixture(scope='session')
def valid_user_data():
    return {
        "email": "your_real_email@example.com",
        "password": "your_real_password"
    }
    
@pytest.fixture(scope='function')
def temp_user(base_url):
    unique_email = f'temp_user_{uuid.uuid4()}@example.com'
    register_response = requests.post(f'{base_url}/api/auth/register', json={
        "email": unique_email,
        "password": "temp_password",
        "name": "Temp User"
    })
    if register_response.status_code != 200:
        raise Exception("Failed to create temporary user.")
    yield register_response.json()["user"], register_response.json()["accessToken"]
    # Удаляем временный аккаунт после окончания теста
    delete_response = requests.delete(f'{base_url}/api/auth/user', headers={'Authorization': f'Bearer {register_response.json()["accessToken"]}'})
    if delete_response.status_code != 200:
        print("Warning: Failed to clean up temporary user.")