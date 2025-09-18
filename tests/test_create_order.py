import pytest
import requests

class TestCreateOrder:
    
    @pytest.fixture(autouse=True)
    def setup(self, base_url):
        self.base_url = base_url
        login_data = {
            "email": "test-order-user@example.com",
            "password": "password123"
        }
        response = requests.post(f'{base_url}/api/auth/login', json=login_data)
        
        if response.status_code == 200:
            self.token = response.json()['accessToken']
        else:
            self.token = None
            pytest.skip("Не удалось авторизоваться")
    
    def test_create_order_with_authorization(self):
        """Создание заказа с авторизацией"""
        if not self.token:
            pytest.skip("Требуется авторизация")
            
        order_data = {
            "ingredients": ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]
        }
        
        response = requests.post(
            f'{self.base_url}/api/orders',
            headers={'Authorization': self.token},
            json=order_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] == True
    
    def test_create_order_with_ingredients(self):
        """Создание заказа с ингредиентами"""
        if not self.token:
            pytest.skip("Требуется авторизация")
            
        order_data = {
            "ingredients": ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]
        }
        
        response = requests.post(
            f'{self.base_url}/api/orders',
            headers={'Authorization': self.token},
            json=order_data
        )
        
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert 'order' in response.json()
        assert 'number' in response.json()['order']

    
    def test_order_without_authorization(self):
        """Создание заказа без авторизации"""
        order_data = {
            "ingredients": ["60d3b41abdacab0026a733c6"]
        }
        
        response = requests.post(
            f'{self.base_url}/api/orders',
            json=order_data
        )
        
        assert response.status_code == 400
    
    def test_order_without_ingredients(self):
        """Создание заказа без ингредиентов"""
        if not self.token:
            pytest.skip("Требуется авторизация")
            
        response = requests.post(
            f'{self.base_url}/api/orders',
            headers={'Authorization': self.token},
            json={"ingredients": []}
        )
        
        assert response.status_code == 400
        assert response.json()['success'] == False
        assert 'Ingredient ids must be provided' in response.json()['message']
    
    def test_order_with_invalid_ingredient_hash(self):
        """Создание заказа с невалидным хешем ингредиента"""
        if not self.token:
            pytest.skip("Требуется авторизация")
            
        order_data = {
            "ingredients": ["invalid_hash_12345"]
        }
        
        response = requests.post(
            f'{self.base_url}/api/orders',
            headers={'Authorization': self.token},
            json=order_data
        )
        
        assert response.status_code in [400, 500]
        if response.status_code == 400:
            assert response.json()['success'] == False