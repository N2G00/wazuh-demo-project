# test_app.py
from app import is_local_ip

def test_local_ip():
    assert is_local_ip("192.168.1.5") == True
    assert is_local_ip("8.8.8.8") == False
    assert is_local_ip("172.16.0.1") == True  # Our new test!