# Student Management System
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
    print("\n" + "=" * 50)
    print("        STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")  # NEW!
    print("6. Exit")
    print("=" * 50)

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

def view_students():
    """Display all students in a table format"""
    print("\n--- ALL STUDENTS ---")
    
    # Check if there are any students
    if not students:
        print("No students found. Please add some students first.")
        return
    
    # Print table header
    print("=" * 60)
    print(f"{'ID':<5} {'Name':<20} {'Age':<5} {'Grade':<10}")
    print("=" * 60)
    
    # Print each student in a row
    for student in students:
        print(f"{student['id']:<5} {student['name']:<20} {student['age']:<5} {student['grade']:<10}")
    
    # Print table footer
    print("=" * 60)
    print(f"Total students: {len(students)}")

def update_student():
    """Update a student's information"""
    print("\n--- UPDATE STUDENT ---")
    
    # First, check if there are any students
    if not students:
        print("❌ No students found. Please add students first.")
        return
    
    # Show all students so user can see which IDs exist
    print("Current students:")
    view_students()
    
    try:
        student_id = int(input("\nEnter the ID of the student to update: "))
    except ValueError:
        print("❌ Error: Please enter a valid number for ID.")
        return
    
    # Search for the student
    student_found = None
    for student in students:
        if student['id'] == student_id:
            student_found = student
            break
    
    # If student not found
    if student_found is None:
        print(f"❌ Error: No student found with ID {student_id}")
        return
    
    # Show current details
    print(f"\n📋 Current details for Student ID {student_id}:")
    print(f"Name: {student_found['name']}")
    print(f"Age: {student_found['age']}")
    print(f"Grade: {student_found['grade']}")
    
    print("\nEnter new details (press Enter to keep current value):")
    
    # Update Name
    new_name = input(f"New name [{student_found['name']}]: ").strip()
    if new_name:  # If user typed something (not empty)
        student_found['name'] = new_name
        print("✅ Name updated!")
    
    # Update Age
    new_age = input(f"New age [{student_found['age']}]: ").strip()
    if new_age:
        try:
            student_found['age'] = int(new_age)
            print("✅ Age updated!")
        except ValueError:
            print("❌ Invalid age. Keeping current age.")
    
    # Update Grade
    new_grade = input(f"New grade [{student_found['grade']}]: ").strip()
    if new_grade:
        student_found['grade'] = new_grade
        print("✅ Grade updated!")
    
    # Save changes to file
    save_students()
    print(f"\n🎉 Student ID {student_id} updated successfully!")

def delete_student():
    """Delete a student from the system"""
    print("\n--- DELETE STUDENT ---")
    
    # First, check if there are any students
    if not students:
        print("❌ No students found. Nothing to delete.")
        return
    
    # Show all students so user can see which IDs exist
    print("Current students:")
    view_students()
    
    try:
        student_id = int(input("\nEnter the ID of the student to delete: "))
    except ValueError:
        print("❌ Error: Please enter a valid number for ID.")
        return
    
    # Search for the student
    student_to_delete = None
    for student in students:
        if student['id'] == student_id:
            student_to_delete = student
            break
    
    # If student not found
    if student_to_delete is None:
        print(f"❌ Error: No student found with ID {student_id}")
        return
    
    # Show student details and confirm deletion
    print(f"\n⚠  WARNING: You are about to PERMANENTLY delete:")
    print(f"   ID: {student_to_delete['id']}")
    print(f"   Name: {student_to_delete['name']}")
    print(f"   Age: {student_to_delete['age']}")
    print(f"   Grade: {student_to_delete['grade']}")
    
    confirm = input("\nAre you sure you want to delete this student? (type 'YES' to confirm): ")
    
    if confirm == "YES":
        # Remove the student from the list
        students.remove(student_to_delete)
        # Save the updated list to file
        save_students()
        print(f"✅ Student '{student_to_delete['name']}' deleted successfully!")
    else:
        print("❌ Deletion cancelled. Student was NOT deleted.")

def search_student():
    """Search for students by ID or name"""
    print("\n--- SEARCH STUDENT ---")
    
    # First, check if there are any students
    if not students:
        print("❌ No students in the system. Please add students first.")
        return
    
    print("How would you like to search?")
    print("1. Search by Student ID")
    print("2. Search by Student Name")
    
    search_choice = input("Enter your choice (1 or 2): ").strip()
    
    # This list will store students we find
    found_students = []
    
    if search_choice == "1":
        # Search by ID
        print("\n--- SEARCH BY ID ---")
        try:
            search_id = int(input("Enter student ID to search for: "))
        except ValueError:
            print("❌ Error: Please enter a valid number for ID.")
            return
        
        # Look for student with matching ID
        for student in students:
            if student['id'] == search_id:
                found_students.append(student)
                break  # Only one student can have this ID
    
    elif search_choice == "2":
        # Search by Name
        print("\n--- SEARCH BY NAME ---")
        search_name = input("Enter student name to search for: ").strip().lower()
        
        if not search_name:
            print("❌ Error: Please enter a name to search.")
            return
        
        # Look for students with matching name (partial match)
        for student in students:
            if search_name in student['name'].lower():
                found_students.append(student)
    
    else:
        print("❌ Invalid choice. Please enter 1 or 2.")
        return
    
    # Display search results
    print(f"\n--- SEARCH RESULTS ---")
    
    if not found_students:
        print("❌ No students found matching your search.")
        return
    
    print(f"✅ Found {len(found_students)} student(s):")
    print("-" * 65)
    print(f"{'ID':<5} {'Name':<20} {'Age':<5} {'Grade':<15}")
    print("-" * 65)
    
    for student in found_students:
        print(f"{student['id']:<5} {student['name']:<20} {student['age']:<5} {student['grade']:<15}")
    
    print("-" * 65)

def main():
    print("🎓 Welcome to Student Management System!")
    
    # Load existing students when program starts
    load_students()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")  # Updated to 1-6
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":  # NEW!
            search_student()
        elif choice == "6":  # Updated from 5 to 6
            print("💾 Saving data...")
            save_students()
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-6.")  # Updated to 1-6
        
        input("\nPress Enter to continue...")

# Start the program
if __name__ == "__main__":
    main()