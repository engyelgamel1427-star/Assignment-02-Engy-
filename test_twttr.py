from twttr import shorten
def test_vowels_lowercase():
    assert shorten("twitter") == "twttr"   
def test_vowels_uppercase():
    assert shorten("TWITTER") == "TWTTR"
def test_no_vowels():       
    assert shorten("rhythm") == "rhythm"
def test_numbers_punctuation():
    assert shorten("123!@#") == "123!@#" 
