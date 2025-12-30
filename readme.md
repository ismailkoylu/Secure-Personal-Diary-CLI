Personal Diary Application

A secure, console-based personal diary application written in Python that allows users to create, manage, and protect their daily thoughts and memories.

Features

User Management
- Secure Authentication: SHA-256 password hashing for user security
- User Registration: Create new accounts with username validation
- Multi-user Support: Multiple users can maintain separate diaries

Diary Management
-Write Entries: Create detailed diary entries with timestamps
- Edit Entries: Modify existing entries with full content editing
- Delete Entries: Remove unwanted entries with confirmation
- Favorite System: Mark important entries as favorites

Search
- Keyword Search: Find entries containing specific words or phrases
- Date Search: Search entries by specific date or date range
- Favorite Filter: View only your marked favorite entries
- Chronological Sorting: Entries automatically sorted by date

Security Features
- Entry Encryption: Protect sensitive entries with Caesar cipher encryption
- Password Protection Individual passwords for encrypted entries
- Secure Storage User passwords hashed with SHA-256

Analytics & Export
- Statistics Dashboard View comprehensive diary statistics
- Export Functionality Export entire diary to text files
- Entry Analytics Track writing patterns and activity

Installation

Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)


Project Structure

personal-diary/
main.py           # Main application & UI
diary.py          # Diary management logic
user.py           # User authentication
encryption.py     # Caesar cipher encryption
requirements.txt  # Python dependencies
README.md         # This file
diaries/          # User diary files (auto-created)
exports/          # Exported diary files (auto-created)
users.json        # User database (auto-created)


Usage Guide

First Time Setup
1. Run the application: py main.py
2. Choose "Register New User" from the main menu
3. Create your username (minimum 3 characters)
4. Set your password (minimum 4 characters)

Writing Your First Entry
1. Login with your credentials
2. Select "Write New Entry"
3. Type your diary entry
4. Press Enter twice to finish
5. Choose if you want to mark as favorite
6. Optionally encrypt the entry with a password

Managing Entries
- View All Entries See all your diary entries with previews
- Search Find specific entries by keyword, date, or date range
- Edit Modify existing entries (content and favorite status)
- Delete Remove entries with confirmation prompt

Security Features
- Encrypted Entries Protect sensitive content with password encryption
- Secure Login Your account password is securely hashed
- Data Isolation Each user's diary is stored separately

Menu Navigation

Main Menu
1. Login - Access your existing diary
2. Register New User - Create a new account
3. Exit - Close the application

Diary Menu
1. Write New Entry - Create a new diary entry
2. View All Entries - Browse all your entries
3. Search Entries - Find specific entries
4. Edit Entry - Modify existing entries
5. Delete Entry - Remove entries
6. View Favorite Entries - See only starred entries
7. Export Diary - Save diary to text file
8. Statistics - View diary analytics
9. Logout - Return to main menu

Technical Details

Architecture
- Modular Design Separated concerns across multiple modules
- Object-Oriented Clean class-based architecture
- Error Handling Comprehensive exception handling
- Type Hints Full type annotation for better code quality

Data Storage
- Users: JSON file with hashed passwords
- Diaries: Plain text files with structured format
- Encryption: Caesar cipher with password-based key generation

Security Implementation
- Password Hashing: SHA-256 for user authentication
- Content Encryption: Caesar cipher for diary entries
- Input Validation: Sanitized user inputs
- Error Masking: No sensitive information in error messages

Statistics Features

The application provides comprehensive statistics including:
- Total number of entries
- Count of favorite entries
- Number of encrypted entries
- First and last entry dates
- Average entry length
- Most active month

Encryption Details

Caesar Cipher Implementation
- Password-based Key MD5 hash of password generates shift value
- Preserve Formatting Non-alphabetic characters remain unchanged
- Case Preservation: Maintains original letter case
- Secure Storage: Encrypted content stored in diary files




File Recovery
- User data stored in `users.json`
- Diary files in `diaries/` directory


Author

**Ismail Koylu**
- Created: May 26, 2025


Acknowledgments

- Built with Python standard library only
