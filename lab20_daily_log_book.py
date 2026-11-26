
# Lab 20 - Daily Log Book

# 1. FUNCTION TO APPEND LOG ENTRY

def append_entry(filename, entry):

    with open(filename, "a") as file:

        file.write(entry + "\n")

    print(f"[SUCCESS] New entry logged to '{filename}'.")


# 2. FUNCTION TO DISPLAY COMPLETE LOG

def display_log(filename):

    with open(filename, "r") as file:

        entries = file.readlines()

        print("\n--- OFFICE DAILY LOG BOOK ---")

        for entry in entries:
            print(entry.strip())

        print("\nTotal Logged Entries:", len(entries))


# 3. MENU-DRIVEN PROGRAM

filename = "daily_log.txt"

while True:

    print("\n================================")
    print("         OFFICE DAILY LOG BOOK")
    print("================================")

    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    # OPTION 1: ADD LOG ENTRY

    if choice == "1":

        entry = input("Enter log entry: ")

        if entry.strip() == "":
            print("[ERROR] Log entry cannot be empty.")

        else:
            append_entry(filename, entry)


    # OPTION 2: DISPLAY COMPLETE LOG

    elif choice == "2":

        display_log(filename)


    # OPTION 3: EXIT

    elif choice == "3":

        print("\nThank you for using the Daily Log Book. Goodbye!")

        break


    # INVALID CHOICE

    else:

        print("[ERROR] Invalid choice! Please enter a number between 1 and 3.")
