import pytest
from app.string_utils import reverse_string, capitalize_string

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    with pytest.raises(TypeError):
        reverse_string(123)

def test_capitalize_string():
    assert capitalize_string("hello") == "Hello"
    with pytest.raises(TypeError):
        capitalize_string(123)