"""
Diary Management Module
Handles diary entry creation, editing, searching, and file operations.

Author: Ismail Koylu
Date: 26/05/2025
"""

import os
import uuid
from datetime import datetime
from typing import List, Dict, Optional
from collections import Counter
from encryption import encrypt_text, decrypt_text


class DiaryManager:
    """Manages diary entries for a specific user."""

    def __init__(self, username: str):
        """
        Initialize DiaryManager for a specific user.

        Args:
            username (str): Username of the diary owner
        """
        self.username = username
        self.diary_file = f"diaries/{username}_diary.txt"
        self.entries = []
        self._ensure_diary_folder()
        self.load_entries()

    def _ensure_diary_folder(self):
        """Create diaries folder if it doesn't exist."""
        os.makedirs("diaries", exist_ok=True)

    def _get_current_datetime(self) -> str:
        """
        Get current date and time as string.

        Returns:
            str: Current datetime in YYYY-MM-DD HH:MM:SS format
        """
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def _generate_entry_id(self) -> str:
        """
        Generate unique entry ID.

        Returns:
            str: Unique entry ID
        """
        return str(uuid.uuid4())[:8]

    def load_entries(self):
        """Load all entries from user's diary file."""
        self.entries = []

        if not os.path.exists(self.diary_file):
            return

        try:
            with open(self.diary_file, 'r', encoding='utf-8') as f:
                content = f.read()

            if not content.strip():
                return

            # Split entries by delimiter
            entry_blocks = content.split("=== ENTRY START ===")[1:]

            for block in entry_blocks:
                if "=== ENTRY END ===" in block:
                    entry_data = block.split("=== ENTRY END ===")[0].strip()
                    entry = self._parse_entry(entry_data)
                    if entry:
                        self.entries.append(entry)

        except Exception as e:
            print(f"Error loading entries: {e}")

    def _parse_entry(self, entry_data: str) -> Optional[Dict]:
        """
        Parse a single entry from file format.

        Args:
            entry_data (str): Raw entry data from file

        Returns:
            Optional[Dict]: Parsed entry or None if parsing failed
        """
        lines = entry_data.split('\n')
        entry = {
            'id': '',
            'date': '',
            'favorite': False,
            'encrypted': False,
            'content': ''
        }

        content_start = False
        content_lines = []

        for line in lines:
            line = line.strip()
            if line.startswith("ID:"):
                entry['id'] = line.replace("ID:", "").strip()
            elif line.startswith("Date:"):
                entry['date'] = line.replace("Date:", "").strip()
            elif line.startswith("Favorite:"):
                entry['favorite'] = line.replace("Favorite:", "").strip().lower() == 'true'
            elif line.startswith("Encrypted:"):
                entry['encrypted'] = line.replace("Encrypted:", "").strip().lower() == 'true'
            elif line == "Content:":
                content_start = True
            elif content_start:
                content_lines.append(line)

        if content_lines:
            entry['content'] = '\n'.join(content_lines)
            return entry
        return None

    def save_entries(self) -> bool:
        """
        Save all entries to file.

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(self.diary_file, 'w', encoding='utf-8') as f:
                for entry in self.entries:
                    f.write("=== ENTRY START ===\n")
                    f.write(f"ID: {entry['id']}\n")
                    f.write(f"Date: {entry['date']}\n")
                    f.write(f"Favorite: {entry['favorite']}\n")
                    f.write(f"Encrypted: {entry['encrypted']}\n")
                    f.write("Content:\n")
                    f.write(f"{entry['content']}\n")
                    f.write("=== ENTRY END ===\n\n")
            return True
        except Exception as e:
            print(f"Error saving entries: {e}")
            return False

    def add_entry(self, content: str, is_favorite: bool = False,
                  encrypt: bool = False, password: str = None) -> Optional[str]:
        """
        Add a new diary entry.

        Args:
            content (str): Entry content
            is_favorite (bool): Whether entry is marked as favorite
            encrypt (bool): Whether to encrypt the entry
            password (str): Password for encryption

        Returns:
            Optional[str]: Entry ID if successful, None otherwise
        """
        try:
            if not content.strip():
                return None

            entry_id = self._generate_entry_id()

            # Ensure unique ID
            while any(entry['id'] == entry_id for entry in self.entries):
                entry_id = self._generate_entry_id()

            # Encrypt content if requested
            final_content = content
            if encrypt and password:
                final_content = encrypt_text(content, password)

            entry = {
                'id': entry_id,
                'date': self._get_current_datetime(),
                'favorite': is_favorite,
                'encrypted': encrypt,
                'content': final_content
            }

            self.entries.append(entry)

            if self.save_entries():
                return entry_id
            else:
                # Remove entry if save failed
                self.entries.pop()
                return None

        except Exception as e:
            print(f"Error adding entry: {e}")
            return None

    def get_all_entries(self) -> List[Dict]:
        """
        Get all entries sorted by date (newest first).

        Returns:
            List[Dict]: List of all entries
        """
        return sorted(self.entries, key=lambda x: x['date'], reverse=True)

    def get_entry_by_id(self, entry_id: str) -> Optional[Dict]:
        """
        Get entry by ID.

        Args:
            entry_id (str): Entry ID to search for

        Returns:
            Optional[Dict]: Entry if found, None otherwise
        """
        for entry in self.entries:
            if entry['id'] == entry_id:
                return entry.copy()
        return None

    def decrypt_content(self, encrypted_content: str, password: str) -> Optional[str]:
        """
        Decrypt entry content.

        Args:
            encrypted_content (str): Encrypted content
            password (str): Password for decryption

        Returns:
            Optional[str]: Decrypted content if successful, None if wrong password
        """
        try:
            decrypted = decrypt_text(encrypted_content, password)
            # Simple validation - if decryption is successful,
            # the result should be readable text
            return decrypted
        except Exception:
            return None

    def edit_entry(self, entry_id: str) -> bool:
        """
        Edit an existing entry.

        Args:
            entry_id (str): ID of entry to edit

        Returns:
            bool: True if successful, False otherwise
        """
        entry = self.get_entry_by_id(entry_id)
        if not entry:
            print("Entry not found")
            return False

        try:
            print(f"\nEditing entry {entry_id}")
            print(f"Current date: {entry['date']}")
            print(f"Current favorite status: {'Yes' if entry['favorite'] else 'No'}")
            print(f"Current encryption: {'Yes' if entry['encrypted'] else 'No'}")

            # Handle encrypted content
            current_content = entry['content']
            if entry['encrypted']:
                password = input("Enter password to decrypt current content: ").strip()
                decrypted = self.decrypt_content(current_content, password)
                if decrypted is None:
                    print("Incorrect password")
                    return False
                current_content = decrypted

            print(f"\nCurrent content:\n{current_content}")
            print("\nWhat would you like to edit?")
            print("1. Content only")
            print("2. Favorite status only")
            print("3. Both content and favorite status")

            choice = input("Enter choice (1-3): ").strip()

            # Find the actual entry in the list
            entry_index = -1
            for i, e in enumerate(self.entries):
                if e['id'] == entry_id:
                    entry_index = i
                    break

            if entry_index == -1:
                return False

            if choice in ['1', '3']:
                print("\nEnter new content (press Enter twice to finish):")
                lines = []
                empty_line_count = 0

                while True:
                    try:
                        line = input()
                        if line == "":
                            empty_line_count += 1
                            if empty_line_count >= 2:
                                break
                            lines.append("")
                        else:
                            empty_line_count = 0
                            lines.append(line)
                    except KeyboardInterrupt:
                        print("\nEdit cancelled")
                        return False

                if lines and not all(line.strip() == "" for line in lines):
                    new_content = "\n".join(lines).strip()

                    # If entry was encrypted, encrypt new content with same password
                    if entry['encrypted']:
                        new_content = encrypt_text(new_content, password)

                    self.entries[entry_index]['content'] = new_content

            if choice in ['2', '3']:
                favorite_choice = input("Mark as favorite? (y/n): ").lower().startswith('y')
                self.entries[entry_index]['favorite'] = favorite_choice

            return self.save_entries()

        except Exception as e:
            print(f"Error editing entry: {e}")
            return False

    def delete_entry(self, entry_id: str) -> bool:
        """
        Delete an entry.

        Args:
            entry_id (str): ID of entry to delete

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            for i, entry in enumerate(self.entries):
                if entry['id'] == entry_id:
                    self.entries.pop(i)
                    return self.save_entries()
            return False
        except Exception as e:
            print(f"Error deleting entry: {e}")
            return False

    def search_by_keyword(self, keyword: str) -> List[Dict]:
        """
        Search entries by keyword.

        Args:
            keyword (str): Keyword to search for

        Returns:
            List[Dict]: List of matching entries
        """
        if not keyword:
            return []

        results = []
        keyword_lower = keyword.lower()

        for entry in self.entries:
            content = entry['content']

            # Skip encrypted entries for keyword search
            # (would need password to decrypt and search)
            if entry['encrypted']:
                continue

            if keyword_lower in content.lower():
                results.append(entry.copy())

        return sorted(results, key=lambda x: x['date'], reverse=True)

    def search_by_date(self, date_str: str) -> List[Dict]:
        """
        Search entries by specific date.

        Args:
            date_str (str): Date to search for (YYYY-MM-DD format)

        Returns:
            List[Dict]: List of matching entries
        """
        if not date_str:
            return []

        results = []
        for entry in self.entries:
            if entry['date'].startswith(date_str):
                results.append(entry.copy())

        return sorted(results, key=lambda x: x['date'], reverse=True)

    def search_by_date_range(self, start_date: str, end_date: str) -> List[Dict]:
        """
        Search entries by date range.

        Args:
            start_date (str): Start date (YYYY-MM-DD format)
            end_date (str): End date (YYYY-MM-DD format)

        Returns:
            List[Dict]: List of matching entries
        """
        if not start_date or not end_date:
            return []

        try:
            start_dt = datetime.strptime(start_date, "%Y-%m-%d")
            end_dt = datetime.strptime(end_date, "%Y-%m-%d")

            results = []
            for entry in self.entries:
                entry_date = datetime.strptime(entry['date'][:10], "%Y-%m-%d")
                if start_dt <= entry_date <= end_dt:
                    results.append(entry.copy())

            return sorted(results, key=lambda x: x['date'], reverse=True)

        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD")
            return []

    def get_favorite_entries(self) -> List[Dict]:
        """
        Get all favorite entries.

        Returns:
            List[Dict]: List of favorite entries
        """
        favorites = [entry.copy() for entry in self.entries if entry['favorite']]
        return sorted(favorites, key=lambda x: x['date'], reverse=True)

    def export_diary(self, filename: str) -> bool:
        """
        Export diary to a text file.

        Args:
            filename (str): Name of export file (without extension)

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            os.makedirs("exports", exist_ok=True)
            export_path = f"exports/{filename}.txt"

            with open(export_path, 'w', encoding='utf-8') as f:
                f.write(f"DIARY EXPORT FOR {self.username.upper()}\n")
                f.write(f"Export Date: {self._get_current_datetime()}\n")
                f.write("=" * 60 + "\n\n")

                entries = self.get_all_entries()
                for i, entry in enumerate(entries, 1):
                    f.write(f"ENTRY #{i}\n")
                    f.write(f"ID: {entry['id']}\n")
                    f.write(f"Date: {entry['date']}\n")
                    f.write(f"Favorite: {'Yes' if entry['favorite'] else 'No'}\n")
                    f.write(f"Encrypted: {'Yes' if entry['encrypted'] else 'No'}\n")
                    f.write("-" * 40 + "\n")

                    if entry['encrypted']:
                        f.write("Content: [ENCRYPTED - Cannot display in export]\n")
                    else:
                        f.write(f"Content:\n{entry['content']}\n")

                    f.write("=" * 60 + "\n\n")

            return True

        except Exception as e:
            print(f"Error exporting diary: {e}")
            return False

    def get_statistics(self) -> Dict:
        """
        Get diary statistics.

        Returns:
            Dict: Dictionary containing various statistics
        """
        if not self.entries:
            return {
                'total_entries': 0,
                'favorite_entries': 0,
                'encrypted_entries': 0,
                'first_entry_date': 'N/A',
                'last_entry_date': 'N/A',
                'avg_entry_length': 0,
                'most_active_month': 'N/A'
            }

        # Sort entries by date
        sorted_entries = sorted(self.entries, key=lambda x: x['date'])

        # Basic counts
        total_entries = len(self.entries)
        favorite_entries = sum(1 for entry in self.entries if entry['favorite'])
        encrypted_entries = sum(1 for entry in self.entries if entry['encrypted'])

        # Date statistics
        first_entry_date = sorted_entries[0]['date'][:10]
        last_entry_date = sorted_entries[-1]['date'][:10]

        # Average entry length (only for non-encrypted entries)
        non_encrypted_entries = [entry for entry in self.entries if not entry['encrypted']]
        if non_encrypted_entries:
            total_length = sum(len(entry['content']) for entry in non_encrypted_entries)
            avg_entry_length = total_length / len(non_encrypted_entries)
        else:
            avg_entry_length = 0

        # Most active month
        months = [entry['date'][:7] for entry in self.entries]  # YYYY-MM format
        if months:
            month_counts = Counter(months)
            most_active_month = month_counts.most_common(1)[0][0]
        else:
            most_active_month = 'N/A'

        return {
            'total_entries': total_entries,
            'favorite_entries': favorite_entries,
            'encrypted_entries': encrypted_entries,
            'first_entry_date': first_entry_date,
            'last_entry_date': last_entry_date,
            'avg_entry_length': avg_entry_length,
            'most_active_month': most_active_month
        }
