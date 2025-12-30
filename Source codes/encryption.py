"""
Encryption Module
Handles encryption and decryption of diary entries using Caesar cipher.

Author: Ismail Koylu
Date: 26/05/2025
"""

import hashlib
from typing import Optional

class CaesarCipher:
    """Implements Caesar cipher encryption and decryption."""

    @staticmethod
    def _generate_shift_key(password: str) -> int:
        """
        Generate a shift key from password using hash.

        Args:
            password (str): Password to generate shift from

        Returns:
            int: Shift value between 1-25
        """
        if not password:
            return 13  # Default shift

        # Create hash from password and convert to shift value
        password_hash = hashlib.md5(password.encode('utf-8')).hexdigest()
        # Use first 2 hex digits and convert to int, then mod 25 + 1
        shift = int(password_hash[:2], 16) % 25 + 1
        return shift

    @staticmethod
    def encrypt_text(text: str, password: str) -> str:
        """
        Encrypt text using Caesar cipher with password-based shift.

        Args:
            text (str): Text to encrypt
            password (str): Password for generating shift key

        Returns:
            str: Encrypted text
        """
        if not text:
            return ""

        shift = CaesarCipher._generate_shift_key(password)
        encrypted_chars = []

        for char in text:
            if char.isalpha():
                # Determine if uppercase or lowercase
                is_upper = char.isupper()
                char = char.lower()

                # Apply Caesar cipher shift
                shifted = ord(char) - ord('a')
                shifted = (shifted + shift) % 26
                new_char = chr(shifted + ord('a'))

                # Restore original case
                if is_upper:
                    new_char = new_char.upper()

                encrypted_chars.append(new_char)
            else:
                # Non-alphabetic characters remain unchanged
                encrypted_chars.append(char)

        return ''.join(encrypted_chars)

    @staticmethod
    def decrypt_text(encrypted_text: str, password: str) -> str:
        """
        Decrypt text using Caesar cipher with password-based shift.

        Args:
            encrypted_text (str): Text to decrypt
            password (str): Password for generating shift key

        Returns:
            str: Decrypted text
        """
        if not encrypted_text:
            return ""

        shift = CaesarCipher._generate_shift_key(password)
        decrypted_chars = []

        for char in encrypted_text:
            if char.isalpha():
                # Determine if uppercase or lowercase
                is_upper = char.isupper()
                char = char.lower()

                # Apply reverse Caesar cipher shift
                shifted = ord(char) - ord('a')
                shifted = (shifted - shift) % 26
                new_char = chr(shifted + ord('a'))

                # Restore original case
                if is_upper:
                    new_char = new_char.upper()

                decrypted_chars.append(new_char)
            else:
                # Non-alphabetic characters remain unchanged
                decrypted_chars.append(char)

        return ''.join(decrypted_chars)


# Convenience functions for easier import
def encrypt_text(text: str, password: str) -> str:
    """
    Encrypt text using Caesar cipher.

    Args:
        text (str): Text to encrypt
        password (str): Password for encryption

    Returns:
        str: Encrypted text
    """
    return CaesarCipher.encrypt_text(text, password)


def decrypt_text(encrypted_text: str, password: str) -> str:
    """
    Decrypt text using Caesar cipher.

    Args:
        encrypted_text (str): Text to decrypt
        password (str): Password for decryption

    Returns:
        str: Decrypted text
    """
    return CaesarCipher.decrypt_text(encrypted_text, password)


def verify_password(original_text: str, encrypted_text: str, password: str) -> bool:
    """
    Verify if password is correct by attempting decryption.

    Args:
        original_text (str): Original text for comparison
        encrypted_text (str): Encrypted text to test
        password (str): Password to verify

    Returns:
        bool: True if password is correct, False otherwise
    """
    try:
        decrypted = decrypt_text(encrypted_text, password)
        return decrypted == original_text
    except Exception:
        return False
