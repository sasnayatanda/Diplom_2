import pytest
import requests
import allure
from conftest import BASE_URL, auth_token

class TestCreateOrder:
    
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, auth_token):
        """Создание заказа с авторизацией"""
        order_data = {
            "ingredients": ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]
        }
        
        response = requests.post(
            f'{BASE_URL}/api/orders',
            headers={'Authorization': auth_token},
            json=order_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert 'order' in response.json()
        assert 'name' in response.json()['order']
        assert 'number' in response.json()['order']
        assert 'ingredients' in response.json()['order']
    
    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, auth_token):
        """Создание заказа с ингредиентами"""
        order_data = {
            "ingredients": ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]
        }
        
        response = requests.post(
            f'{BASE_URL}/api/orders',
            headers={'Authorization': auth_token},
            json=order_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert 'order' in response.json()
        assert 'number' in response.json()['order']
        assert 'name' in response.json()['order']
        assert 'status' in response.json()['order']
        assert 'ingredients' in response.json()['order']

    @allure.title("Создание заказа без авторизации")
    def test_order_without_authorization(self):
        """Создание заказа без авторизации"""
        order_data = {
            "ingredients": ["60d3b41abdacab0026a733c6"]
        }
        
        response = requests.post(
            f'{BASE_URL}/api/orders',
            json=order_data
        )
        
        assert response.status_code == 400
        assert response.json()['success'] == False
        assert 'message' in response.json()
        assert 'You should be authorised' in response.json()['message']
    
    @allure.title("Создание заказа без ингредиентов")
    def test_order_without_ingredients(self, auth_token):
        """Создание заказа без ингредиентов"""
        response = requests.post(
            f'{BASE_URL}/api/orders',
            headers={'Authorization': auth_token},
            json={"ingredients": []}
        )
        
        assert response.status_code == 400
        assert response.json()['success'] == False
        assert 'message' in response.json()
        assert 'Ingredient ids must be provided' in response.json()['message']
    
    @allure.title("Создание заказа с невалидным хешем ингредиента")
    def test_order_with_invalid_ingredient_hash(self, auth_token):
        """Создание заказа с невалидным хешем ингредиента"""
        order_data = {
            "ingredients": ["invalid_hash_12345"]
        }
        
        response = requests.post(
            f'{BASE_URL}/api/orders',
            headers={'Authorization': auth_token},
            json=order_data
        )
        
        assert response.status_code == 500
        assert response.json()['success'] == False
        if response.status_code == 500:
            assert 'message' in response.json()