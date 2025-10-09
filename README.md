# Student Management System

A comprehensive Python-based application for managing student records with full CRUD operations and JSON data storage.

##  Project Overview

This Student Management System is a console application built in Python that allows educational staff to efficiently manage student records. The system provides a user-friendly menu interface with complete Create, Read, Update, Delete, and Search functionality.

##  Features

- Add New Students: Automatically generates unique student IDs
- View All Students: Displays records in a clean, formatted table
- Update Student Information: Modify name, age, or grade with smart field updating
- Delete Students: Safe deletion with confirmation to prevent accidents
- Search Functionality: Find students by ID or name (supports partial matches)
- Data Persistence: Automatically saves to and loads from JSON file
- Input Validation: Comprehensive error handling for invalid inputs
- User-Friendly Interface: Clear menus and prompts with visual feedback

##  File Structure
student_management_system/
├──main.py              # Main application file
├──students.json        # Data storage (auto-created)
├──README.md           # Project documentation
└──.git/              # Git version control (hidden)

## Data Model

Each student record is stored in JSON format with the following structure:

```json
{
    "id": 11,
    "name": "Samson",
    "age": 12,
    "grade": "Year 2"
}
Installation & Setup

Prerequisites

· Python 3.6 or higher
· No additional libraries required (uses built-in modules only)

Running the Application

1. Download the project files to a folder named student_management_system
2. Open terminal/command prompt and navigate to the project folder:
   bash
   cd student_management_system
   
3. Run the application:
   bash
   python main.py
   
4. Follow the menu prompts to manage student records

📖 Usage Guide

Main Menu Options:

1. Add Student
   · Enter student name, age, and grade
   · System automatically assigns unique ID
   · Data is immediately saved to file
2. View Students
   · Displays all students in a formatted table
   · Shows ID, Name, Age, and Grade columns
   · Includes total student count
3. Update Student
   · Enter student ID to modify
   · View current details
   · Update individual fields (press Enter to keep current values)
   · Changes saved automatically
4. Delete Student
   · Enter student ID to delete
   · View student details for confirmation
   · Type 'YES' to confirm deletion
   · Prevents accidental data loss
5. Search Student
   · Search by Student ID (exact match)
   · Search by Student Name (partial, case-insensitive)
   · Displays results in table format
6. Exit
   · Saves all data automatically
   · Gracefully closes the application

🔧 Technical Details

Programming Concepts Demonstrated:

· Variables and Data Types: Strings, integers, lists, dictionaries
· Functions: Modular code organization with clear responsibilities
· Loops: While loops for menu system, for loops for data processing
· Conditionals: If/elif/else statements for menu choices and validation
· Error Handling: Try/except blocks for robust input validation
· File Handling: JSON read/write operations for data persistence
· Data Structures: Lists and dictionaries for student records

Modules Used:

· json: For data serialization and file storage
· os: For file existence checks and path operations

📝 Version Control

This project was developed using Git with meaningful commit messages to demonstrate progress:


Add: add search student by ID and name
Add: add delete student with confirmation
Add: add update student functionality
Add: add view students in table format
Add: add student data structure and file saving
Add: initial project setup with main menu


🐛 Common Issues & Solutions

File Not Found Error

· Issue: "students.json not found"
· Solution: File is created automatically on first run

Permission Errors

· Issue: "Permission denied" when saving
· Solution: Ensure write permissions in project directory

Invalid Input Handling

· Issue: Program crashes with invalid input
· Solution: Built-in validation prevents crashes and provides helpful error messages

Data Corruption

· Issue: "Invalid JSON" errors
· Solution: Program creates new file if corruption is detected

📞 Support

For questions or issues with this Student Management System, please check:

1. Ensure Python 3.6+ is installed and in PATH
2. Verify all files are in the same directory
3. Check file permissions for read/write access

👨‍💻 Developer

Developed as a Python learning project demonstrating fundamental programming concepts and practical application development.

---

Note: This project uses only Python standard library modules, requiring no additional package installation. The application is designed to be beginner-friendly while demonstrating professional development practices.