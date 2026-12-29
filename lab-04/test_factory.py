import pytest
from bank import BankAccount

@pytest.fixture
def make_account():
    def _make(balance):
        return BankAccount(balance)
    return _make

def test_create_accounts(make_account):
    a = make_account(100)
    b = make_account(200)
    assert a.balance == 100
    assert b.balance == 200

@pytest.fixture
def make_user():
    users = []

    def _make(name, role="user"):
        user = {"name": name, "role": role}
        users.append(user)
        return user

    yield _make
    users.clear()

def test_create_user(make_user):
    user = make_user("Alice")
    assert user["role"] == "user"