import pytest
from gilded_rose import Rules

@pytest.fixture
def default_rules():
    return Rules()
