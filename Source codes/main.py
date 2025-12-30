
"""
Personal Diary Application
Main entry point for the console-based diary application.

Author: Ismail Koylu
Date: 26/05/2025
"""

import os
import sys
from user import UserManager
from diary import DiaryManager


class DiaryApp:
    """Main application class that handles the user interface and program flow."""

    def __init__(self):
        """Initialize the diary application."""
        self.user_manager = UserManager()
        self.diary_manager = None
        self.current_user = None

    def display_main_menu(self):
        """Display the main menu options."""
        print("\n" + "=" * 50)
        print("     PERSONAL DIARY APPLICATION ")
        print("=" * 50)
        print("1. Login")
        print("2. Register New User")
        print("3. Exit")
        print("-" * 50)

    def display_diary_menu(self):
        """Display the diary management menu."""
        print("\n" + "=" * 50)
        print(f"    Welcome, {self.current_user}! ")
        print("=" * 50)
        print("1. Write New Entry")
        print("2. View All Entries")
        print("3. Search Entries")
        print("4. Edit Entry")
        print("5. Delete Entry")
        print("6. View Favorite Entries")
        print("7. Export Diary")
        print("8. Statistics")
        print("9. Logout")
        print("-" * 50)

    def get_user_choice(self, max_choice):
        """Get and validate user input for menu choices."""
        while True:
            try:
                choice = int(input(f"Enter your choice (1-{max_choice}): "))
                if 1 <= choice <= max_choice:
                    return choice
                else:
                    print(f" Please enter a number between 1 and {max_choice}")
            except ValueError:
                print(" Please enter a valid number")
            except KeyboardInterrupt:
                print("\n Goodbye!")
                sys.exit(0)

    def handle_login(self):
        """Handle user login process."""
        print("\n LOGIN")
        print("-" * 20)
        username = input("Username: ").strip()
        if not username:
            print(" Username cannot be empty")
            return False

        password = input("Password: ").strip()
        if not password:
            print(" Password cannot be empty")
            return False

        if self.user_manager.authenticate_user(username, password):
            self.current_user = username
            self.diary_manager = DiaryManager(username)
            print(f"Welcome back, {username}!")
            return True
        else:
            print("Invalid username or password")
            return False

    def handle_registration(self):
        """Handle new user registration."""
        print("\nREGISTER NEW USER")
        print("-" * 25)

        while True:
            username = input("Choose a username: ").strip()
            if not username:
                print("Username cannot be empty")
                continue

            if self.user_manager.user_exists(username):
                print("Username already exists. Please choose another.")
                continue

            if len(username) < 3:
                print("Username must be at least 3 characters long")
                continue

            break

        while True:
            password = input("Choose a password: ").strip()
            if not password:
                print("Password cannot be empty")
                continue

            if len(password) < 4:
                print("Password must be at least 4 characters long")
                continue

            confirm_password = input("Confirm password: ").strip()
            if password != confirm_password:
                print("Passwords do not match")
                continue

            break

        if self.user_manager.register_user(username, password):
            print(f"User '{username}' registered successfully!")
            return True
        else:
            print("Registration failed. Please try again.")
            return False

    def handle_diary_operations(self):
        """Handle diary-related operations after login."""
        while True:
            self.display_diary_menu()
            choice = self.get_user_choice(9)

            if choice == 1:
                self.write_new_entry()
            elif choice == 2:
                self.view_all_entries()
            elif choice == 3:
                self.search_entries()
            elif choice == 4:
                self.edit_entry()
            elif choice == 5:
                self.delete_entry()
            elif choice == 6:
                self.view_favorite_entries()
            elif choice == 7:
                self.export_diary()
            elif choice == 8:
                self.show_statistics()
            elif choice == 9:
                print(f"Goodbye, {self.current_user}!")
                self.current_user = None
                self.diary_manager = None
                break

    def write_new_entry(self):
        """Handle writing a new diary entry."""
        print("\nWRITE NEW ENTRY")
        print("-" * 20)
        print("Enter your diary entry (press Enter twice to finish):")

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
                print("\nEntry cancelled")
                return

        if not lines or all(line.strip() == "" for line in lines):
            print("Entry cannot be empty")
            return

        content = "\n".join(lines).strip()

        # Ask for additional options
        is_favorite = input("\nMark as favorite? (y/n): ").lower().startswith('y')

        encrypt_choice = input("Encrypt this entry? (y/n): ").lower().startswith('y')
        password = None
        if encrypt_choice:
            password = input("Enter encryption password: ").strip()
            if not password:
                print("Encryption password cannot be empty")
                encrypt_choice = False

        entry_id = self.diary_manager.add_entry(content, is_favorite, encrypt_choice, password)
        if entry_id:
            print(f"Entry saved successfully! (ID: {entry_id})")
        else:
            print("Failed to save entry")

    def view_all_entries(self):
        """Display all diary entries."""
        print("\nALL ENTRIES")
        print("-" * 15)

        entries = self.diary_manager.get_all_entries()
        if not entries:
            print("No entries found. Start writing your first entry!")
            return

        for entry in entries:
            self.display_entry_summary(entry)

        # Option to view full entry
        if entries:
            print("\nEnter entry ID to view full content (or press Enter to go back):")
            entry_id = input().strip()
            if entry_id:
                self.view_full_entry(entry_id)

    def view_full_entry(self, entry_id):
        """Display full content of a specific entry."""
        entry = self.diary_manager.get_entry_by_id(entry_id)
        if not entry:
            print("Entry not found")
            return

        print("\n" + "=" * 60)
        print(f"Date: {entry['date']}")
        print(f"ID: {entry['id']}")
        print(f"Favorite: {'Yes' if entry['favorite'] else 'No'}")
        print(f"Encrypted: {'Yes' if entry['encrypted'] else 'No'}")
        print("-" * 60)

        content = entry['content']
        if entry['encrypted']:
            password = input("Enter password to decrypt: ").strip()
            decrypted_content = self.diary_manager.decrypt_content(content, password)
            if decrypted_content is None:
                print("Incorrect password")
                return
            content = decrypted_content

        print("Content:")
        print(content)
        print("=" * 60)

    def display_entry_summary(self, entry):
        """Display a summary of an entry."""
        content_preview = entry['content'][:50] + "..." if len(entry['content']) > 50 else entry['content']

        # Handle encrypted entries
        if entry['encrypted']:
            content_preview = "[ENCRYPTED ENTRY]"

        favorite_mark = "⭐" if entry['favorite'] else "  "
        encrypted_mark = "🔒" if entry['encrypted'] else "  "

        print(f"{favorite_mark}{encrypted_mark} [{entry['id']}] {entry['date']} - {content_preview}")

    def search_entries(self):
        """Handle searching entries."""
        print("\n🔍 SEARCH ENTRIES")
        print("-" * 17)
        print("1. Search by keyword")
        print("2. Search by date")
        print("3. Search by date range")

        choice = self.get_user_choice(3)

        if choice == 1:
            keyword = input("Enter keyword to search: ").strip()
            if keyword:
                results = self.diary_manager.search_by_keyword(keyword)
                self.display_search_results(results, f"keyword '{keyword}'")

        elif choice == 2:
            date_str = input("Enter date (YYYY-MM-DD): ").strip()
            results = self.diary_manager.search_by_date(date_str)
            self.display_search_results(results, f"date '{date_str}'")

        elif choice == 3:
            start_date = input("Enter start date (YYYY-MM-DD): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD): ").strip()
            results = self.diary_manager.search_by_date_range(start_date, end_date)
            self.display_search_results(results, f"date range '{start_date}' to '{end_date}'")

    def display_search_results(self, results, search_term):
        """Display search results."""
        if not results:
            print(f"No entries found for {search_term}")
            return

        print(f"\nSearch results for {search_term} ({len(results)} found):")
        print("-" * 50)

        for entry in results:
            self.display_entry_summary(entry)

        # Option to view full entry
        print("\nEnter entry ID to view full content (or press Enter to go back):")
        entry_id = input().strip()
        if entry_id:
            self.view_full_entry(entry_id)

    def edit_entry(self):
        """Handle editing an existing entry."""
        print("\nEDIT ENTRY")
        print("-" * 13)

        entry_id = input("Enter entry ID to edit: ").strip()
        if not entry_id:
            print("Entry ID cannot be empty")
            return

        if self.diary_manager.edit_entry(entry_id):
            print("Entry updated successfully!")
        else:
            print("Failed to update entry")

    def delete_entry(self):
        """Handle deleting an entry."""
        print("\nDELETE ENTRY")
        print("-" * 15)

        entry_id = input("Enter entry ID to delete: ").strip()
        if not entry_id:
            print("Entry ID cannot be empty")
            return

        entry = self.diary_manager.get_entry_by_id(entry_id)
        if not entry:
            print("Entry not found")
            return

        print(f"\nEntry to delete:")
        self.display_entry_summary(entry)

        confirm = input("\nAre you sure you want to delete this entry? (yes/no): ").lower()
        if confirm == 'yes':
            if self.diary_manager.delete_entry(entry_id):
                print("Entry deleted successfully!")
            else:
                print("Failed to delete entry")
        else:
            print("Deletion cancelled")

    def view_favorite_entries(self):
        """Display favorite entries."""
        print("\n⭐ FAVORITE ENTRIES")
        print("-" * 18)

        favorites = self.diary_manager.get_favorite_entries()
        if not favorites:
            print("No favorite entries found.")
            return

        for entry in favorites:
            self.display_entry_summary(entry)

        # Option to view full entry
        print("\nEnter entry ID to view full content (or press Enter to go back):")
        entry_id = input().strip()
        if entry_id:
            self.view_full_entry(entry_id)

    def export_diary(self):
        """Handle diary export."""
        print("\nEXPORT DIARY")
        print("-" * 14)

        filename = input("Enter filename (without extension): ").strip()
        if not filename:
            filename = f"{self.current_user}_diary_export"

        if self.diary_manager.export_diary(filename):
            print(f"Diary exported successfully as '{filename}.txt'")
        else:
            print("Export failed")

    def show_statistics(self):
        """Display diary statistics."""
        print("\nDIARY STATISTICS")
        print("-" * 19)

        stats = self.diary_manager.get_statistics()

        print(f"Total entries: {stats['total_entries']}")
        print(f"Favorite entries: {stats['favorite_entries']}")
        print(f"Encrypted entries: {stats['encrypted_entries']}")
        print(f"First entry date: {stats['first_entry_date']}")
        print(f"Last entry date: {stats['last_entry_date']}")
        print(f"Average entry length: {stats['avg_entry_length']:.1f} characters")

        if stats['most_active_month']:
            print(f"Most active month: {stats['most_active_month']}")

    def run(self):
        """Main application loop."""
        print("Starting Personal Diary Application...")

        # Create necessary directories
        os.makedirs("diaries", exist_ok=True)
        os.makedirs("exports", exist_ok=True)

        try:
            while True:
                self.display_main_menu()
                choice = self.get_user_choice(3)

                if choice == 1:  # Login
                    if self.handle_login():
                        self.handle_diary_operations()

                elif choice == 2:  # Register
                    self.handle_registration()

                elif choice == 3:  # Exit
                    print("👋 Thank you for using Personal Diary Application!")
                    break

        except KeyboardInterrupt:
            print("\nGoodbye!")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please restart the application.")


if __name__ == "__main__":
    app = DiaryApp()
    app.run()
