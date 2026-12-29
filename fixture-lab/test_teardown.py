import os
import pytest

@pytest.fixture
def temp_file():
    name = "test_data.txt"
    with open(name, "w") as f:
        f.write("test content")
    yield name
    os.remove(name)

def test_file_exists(temp_file):
    assert os.path.exists(temp_file)

def test_file_content(temp_file):
    with open(temp_file) as f:
        assert f.read() == "test content"