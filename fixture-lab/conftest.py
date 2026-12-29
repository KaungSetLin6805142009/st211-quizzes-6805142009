import pytest
from bank import BankAccount

@pytest.fixture
def empty_account():
    return BankAccount(0)

@pytest.fixture
def funded_account():
    return BankAccount(1000)

@pytest.fixture
def sample_users():
    return [
        {"name": "Alice", "role": "admin"},
        {"name": "Bob", "role": "user"},
        {"name": "Carol", "role": "user"}
    ]