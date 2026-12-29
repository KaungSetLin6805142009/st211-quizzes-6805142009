import pytest

@pytest.fixture(scope="function")
def function_setup():
    print("Function setup")

@pytest.fixture(scope="module")
def module_setup():
    print("Module setup")

def test_a(function_setup, module_setup):
    assert True

def test_b(function_setup, module_setup):
    assert True

def test_c(function_setup, module_setup):
    assert True