"""
User Management Module
Handles user authentication, registration, and data storage.

Author: Ismail Koylu
Date: 26/05/2025
"""

import json
import hashlib
import os
from typing import Dict, Optional


class UserManager:
    """Manages user authentication and registration."""

    def __init__(self, users_file: str = "users.json"):
        """
        Initialize UserManager with specified users file.

        Args:
            users_file (str): Path to the users JSON file
        """
        self.users_file = users_file
        self.users_data = self._load_users()

    def _load_users(self) -> Dict:
        """
        Load users data from JSON file.

        Returns:
            Dict: Dictionary containing user data
        """
        try:
            if os.path.exists(self.users_file):
                with open(self.users_file, 'r', encoding='utf-8') as file:
                    return json.load(file)
            else:
                return {}
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: Could not load users file: {e}")
            return {}

    def _save_users(self) -> bool:
        """
        Save users data to JSON file.

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(self.users_file, 'w', encoding='utf-8') as file:
                json.dump(self.users_data, file, indent=2, ensure_ascii=False)
            return True
        except IOError as e:
            print(f"Error: Could not save users file: {e}")
            return False

    def _hash_password(self, password: str) -> str:
        """
        Hash password using SHA-256.

        Args:
            password (str): Plain text password

        Returns:
            str: Hashed password
        """
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def register_user(self, username: str, password: str) -> bool:
        """
        Register a new user.

        Args:
            username (str): Username for the new user
            password (str): Password for the new user

        Returns:
            bool: True if registration successful, False otherwise
        """
        try:
            # Check if username already exists
            if username in self.users_data:
                return False

            # Validate inputs
            if not username or not password:
                return False

            if len(username.strip()) < 3:
                return False

            if len(password.strip()) < 4:
                return False

            # Hash password and store user
            hashed_password = self._hash_password(password)
            self.users_data[username] = {
                "password": hashed_password,
                "created_date": self._get_current_datetime()
            }

            return self._save_users()

        except Exception as e:
            print(f"Error during registration: {e}")
            return False

    def authenticate_user(self, username: str, password: str) -> bool:
        """
        Authenticate user login.

        Args:
            username (str): Username to authenticate
            password (str): Password to verify

        Returns:
            bool: True if authentication successful, False otherwise
        """
        try:
            if not username or not password:
                return False

            if username not in self.users_data:
                return False

            hashed_password = self._hash_password(password)
            stored_password = self.users_data[username]["password"]

            return hashed_password == stored_password

        except Exception as e:
            print(f"Error during authentication: {e}")
            return False

    def user_exists(self, username: str) -> bool:
        """
        Check if user exists.

        Args:
            username (str): Username to check

        Returns:
            bool: True if user exists, False otherwise
        """
        return username in self.users_data

    def get_user_info(self, username: str) -> Optional[Dict]:
        """
        Get user information.

        Args:
            username (str): Username to get info for

        Returns:
            Optional[Dict]: User information or None if not found
        """
        if username in self.users_data:
            user_info = self.users_data[username].copy()
            # Remove password from returned info for security
            user_info.pop('password', None)
            return user_info
        return None

    def change_password(self, username: str, old_password: str, new_password: str) -> bool:
        """
        Change user password.

        Args:
            username (str): Username
            old_password (str): Current password
            new_password (str): New password

        Returns:
            bool: True if password changed successfully, False otherwise
        """
        try:
            # Authenticate with old password
            if not self.authenticate_user(username, old_password):
                return False

            # Validate new password
            if len(new_password.strip()) < 4:
                return False

            # Update password
            hashed_new_password = self._hash_password(new_password)
            self.users_data[username]["password"] = hashed_new_password
            self.users_data[username]["password_changed"] = self._get_current_datetime()

            return self._save_users()

        except Exception as e:
            print(f"Error changing password: {e}")
            return False

    def delete_user(self, username: str, password: str) -> bool:
        """
        Delete user account.

        Args:
            username (str): Username to delete
            password (str): Password for confirmation

        Returns:
            bool: True if user deleted successfully, False otherwise
        """
        try:
            # Authenticate user
            if not self.authenticate_user(username, password):
                return False

            # Remove user from data
            if username in self.users_data:
                del self.users_data[username]

                # Also delete user's diary file if it exists
                diary_file = f"diaries/{username}_diary.txt"
                if os.path.exists(diary_file):
                    os.remove(diary_file)

                return self._save_users()

            return False

        except Exception as e:
            print(f"Error deleting user: {e}")
            return False

    def get_all_users(self) -> list:
        """
        Get list of all usernames (for admin purposes).

        Returns:
            list: List of all usernames
        """
        return list(self.users_data.keys())

    def get_user_count(self) -> int:
        """
        Get total number of registered users.

        Returns:
            int: Number of registered users
        """
        return len(self.users_data)

    def _get_current_datetime(self) -> str:
        """
        Get current date and time as string.

        Returns:
            str: Current datetime in YYYY-MM-DD HH:MM:SS format
        """
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def validate_username(self, username: str) -> tuple:
        """
        Validate username format and availability.

        Args:
            username (str): Username to validate

        Returns:
            tuple: (is_valid: bool, message: str)
        """
        if not username or not username.strip():
            return False, "Username cannot be empty"

        username = username.strip()

        if len(username) < 3:
            return False, "Username must be at least 3 characters long"

        if len(username) > 20:
            return False, "Username cannot be longer than 20 characters"

        # Check for valid characters (alphanumeric and underscore)
        if not username.replace('_', '').isalnum():
            return False, "Username can only contain letters, numbers, and underscores"

        if self.user_exists(username):
            return False, "Username already exists"

        return True, "Username is valid"

    def validate_password(self, password: str) -> tuple:
        """
        Validate password strength.

        Args:
            password (str): Password to validate

        Returns:
            tuple: (is_valid: bool, message: str)
        """
        if not password:
            return False, "Password cannot be empty"

        if len(password) < 4:
            return False, "Password must be at least 4 characters long"

        if len(password) > 50:
            return False, "Password cannot be longer than 50 characters"

        # Check for at least one letter and one number (optional stronger validation)
        has_letter = any(c.isalpha() for c in password)
        has_number = any(c.isdigit() for c in password)

        if not has_letter or not has_number:
            return True, "Password is acceptable (consider adding both letters and numbers for better security)"

        return True, "Password is strong"
