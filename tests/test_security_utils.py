"""Unit tests for password strength, PBKDF2 hashing, and filename sanitization."""

from backend.app.core.filename import sanitize_filename
from backend.app.core.security import hash_password, verify_password
from backend.app.core.validators import is_strong_password, validate_password_strength


def test_password_strength_rules():
    assert is_strong_password("EcoVision#2026") is True
    errors = validate_password_strength("weak")
    assert len(errors) >= 3


def test_pbkdf2_hash_round_trip():
    hashed = hash_password("SecurePass1!")
    assert verify_password("SecurePass1!", hashed) is True
    assert verify_password("WrongPass1!", hashed) is False
    assert verify_password("anything", "malformed") is False


def test_sanitize_filename_blocks_traversal():
    assert sanitize_filename("../../etc/passwd") == "passwd"
    assert sanitize_filename("..\..\secret.png") == "secret.png"
    assert sanitize_filename("   ") == "upload.jpg"
    assert sanitize_filename("my plastic bottle (1).JPG") == "my_plastic_bottle_1_.JPG"
