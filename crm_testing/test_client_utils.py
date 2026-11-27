from client_utils import is_valid_email
from client_utils import is_valid_email

def test_valid_email():
    assert is_valid_email("user@gmail.com") == True

def test_invalid_email():
    assert is_valid_email("usergmail.com") == False

def test_empty_email():
    assert is_valid_email("") == False

def test_email_without_domain():
    assert is_valid_email("user@") == False

def test_email_with_numbers():
    assert is_valid_email("user123@gmail.com") == True

def test_email_without_extension():
    assert is_valid_email("user@gmail") == False

def test_non_string_email():
    assert is_valid_email(12345) == False