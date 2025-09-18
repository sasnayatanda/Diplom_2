import pytest
import requests

BASE_URL = 'https://stellarburgers.nomoreparties.site'

@pytest.fixture(scope='session')
def base_url():
    return BASE_URL