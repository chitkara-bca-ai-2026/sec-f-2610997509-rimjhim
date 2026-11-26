
import os


def write_notes(filename, content):

    with open(filename, "w") as file:
        file.write(content)

    print("[SUCCESS] Notes successfully saved to 'notes.txt'.")


def read_notes(filename):

    if os.path.exists(filename):

        with open(filename, "r") as file:

            content = file.read()

            return content

    else:

        return "No notes file exists yet."


filename = "notes.txt"

while True:

    print("\n================================")
    print("      STUDENT NOTES MANAGEMENT SYSTEM")
    print("================================")

    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")


    if choice == "1":

        content = input("Enter notes to save: ")

        write_notes(filename, content)


    elif choice == "2":

        print("\n--- Notes Content (notes.txt) ---")

        result = read_notes(filename)

        print(result)

    elif choice == "3":

        print("\nThank you for using the Notes Management System. Goodbye!")

        break

    else:

        print("[ERROR] Invalid choice! Please enter a number between 1 and 3.")
