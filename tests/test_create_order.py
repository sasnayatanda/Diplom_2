import pytest
import requests

class TestCreateOrder:
    def test_order_with_authorization(base_url):
        user_response = requests.post(f'{base_url}/api/auth/login', json={
            "email": "valid@example.com",
            "password": "password"
        })
        token = user_response.json()['accessToken']
    
        order_response = requests.post(
            f'{base_url}/api/orders',
            headers={'Authorization': f'Bearer {token}'},
            json={"ingredients": ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]}
        )
        assert order_response.status_code == 200
        assert order_response.json()['success'] is True
        
    def test_order_without_authorization(base_url):
        order_response = requests.post(f'{base_url}/api/orders', json={"ingredients": ["60d3b41abdacab0026a733c6"]})
        assert order_response.status_code == 401
        assert not order_response.json()['success']
        assert order_response.json()['message'] == 'You should be authorised'
        
    def test_order_with_ingredients(base_url):
        user_response = requests.post(f'{base_url}/api/auth/login', json={
            "email": "valid@example.com",
            "password": "password"
        })
        token = user_response.json()['accessToken']
    
        order_response = requests.post(
            f'{base_url}/api/orders',
            headers={'Authorization': f'Bearer {token}'},
            json={"ingredients": ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]}
        )
        assert order_response.status_code == 200
        assert order_response.json()['success'] is True
        
    def test_order_without_ingredients(base_url):
        user_response = requests.post(f'{base_url}/api/auth/login', json={
            "email": "valid@example.com",
            "password": "password"
        })
        token = user_response.json()['accessToken']
    
        order_response = requests.post(
            f'{base_url}/api/orders',
            headers={'Authorization': f'Bearer {token}'},
            json={}
        )
        assert order_response.status_code == 400
        assert not order_response.json()['success']
        assert order_response.json()['message'] == 'Ingredient ids must be provided'
        
    def test_order_with_invalid_hash(base_url):
        user_response = requests.post(f'{base_url}/api/auth/login', json={
            "email": "valid@example.com",
            "password": "password"
        })
        token = user_response.json()['accessToken']

        order_response = requests.post(
            f'{base_url}/api/orders',
            headers={'Authorization': f'Bearer {token}'},
            json={"ingredients": ["invalid-hash"]}
        )
        assert order_response.status_code == 500
        assert not order_response.json()['success']