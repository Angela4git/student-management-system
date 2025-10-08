# Student Management System - STEP 2
import json
import os

# File to store student data
DATA_FILE = "students.json"

# List to hold all students
students = []

def load_students():
    """Load students from the JSON file when program starts"""
    global students
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as file:
                students = json.load(file)
            print(f"✅ Loaded {len(students)} students from file.")
        else:
            students = []
            print("📝 No existing data file. Starting fresh.")
    except Exception as e:
        print(f"❌ Error loading students: {e}")
        students = []

def save_students():
    """Save students to the JSON file"""
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(students, file, indent=4)
        print("💾 Students saved successfully!")
    except Exception as e:
        print(f"❌ Error saving students: {e}")

def display_menu():
    print("\n" + "=" * 40)
    print("    STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    print("=" * 40)

def add_student():
    """Add a new student to the system"""
    print("\n--- ADD NEW STUDENT ---")
    
    # Get student details
    name = input("Enter student name: ").strip()
    age = input("Enter student age: ").strip()
    grade = input("Enter student grade (e.g., Year 10): ").strip()
    
    # Generate unique ID
    if students:
        new_id = max(student['id'] for student in students) + 1
    else:
        new_id = 1
    
    # Create new student
    new_student = {
        'id': new_id,
        'name': name,
        'age': age,
        'grade': grade
    }
    
    # Add to list and save
    students.append(new_student)
    save_students()
    
    print(f"✅ Student '{name}' added successfully!")
    print(f"   Student ID: {new_id}")

def main():
    print("🎓 Welcome to Student Management System!")
    
    # Load existing students when program starts
    load_students()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            print("View students feature coming next!")
        elif choice == "3":
            print("💾 Saving data...")
            save_students()
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-3.")
        
        input("\nPress Enter to continue...")

# Start the program
if __name__ == "__main__":
    main()