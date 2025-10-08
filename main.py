# Student Management System
print("Welcome to Student Management System!")
print("This is just the beginning!")

students = []

def display_menu():
    print("\n=== MAIN MENU ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

def main():
    while True:
        display_menu()
        choice = input("Choose 1-3: ")
        
        if choice == "1":
            print("Add student feature coming soon!")
        elif choice == "2":
            print("View students feature coming soon!")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

# Start the program
if __name__ == "_main_":
    main()