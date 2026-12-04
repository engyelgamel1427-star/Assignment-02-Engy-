import pytest
from plates import is_valid 
def test_length():
    assert is_valid("A") == False
    assert is_valid("AB") == True
    assert is_valid("ABCDEF") == True
    assert is_valid("ABCDEFG") == False
def test_start_with_letters():
    assert is_valid("AB") == True
    assert is_valid("1A") == False
    assert is_valid("A1") == False
def test_numbers():
    assert is_valid("AB123") == True
    assert is_valid("AB012") == False
    assert is_valid("AB12C") == False
def test_punctuation():
    assert is_valid("AB12") == True
    assert is_valid("AB!@#") == False
    assert is_valid("AB 12") == False   
