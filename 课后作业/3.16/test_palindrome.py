import pytest
from palindrome import is_palindrome

def test_simple_palindrome():
    assert is_palindrome("madam") is True

def test_case_insensitive():
    assert is_palindrome("RaceCar") is True

def test_with_spaces():
    assert is_palindrome("nurses run") is True

def test_not_palindrome():
    assert is_palindrome("hello") is False

def test_empty_string():
    assert is_palindrome("") is True
