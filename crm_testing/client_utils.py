import re

def is_valid_email(email):
    if not isinstance(email, str):
        return False

    pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'
    return bool(re.fullmatch(pattern, email))