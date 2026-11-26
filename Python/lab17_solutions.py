
# Lab 17 - Student Records Handling

# 1. INITIAL DATA SETUP

students = {
    "101": {
        "Name": "Aman",
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Marks": [92, 88, 95]
    }
}


# 2. FUNCTION: CALCULATE TOTAL MARKS

def calculate_total(marks):
    return sum(marks)


# 3. FUNCTION: CALCULATE TOTAL AND AVERAGE

def calculate_results(marks):

    total = calculate_total(marks)
    average = total / len(marks)

    return total, average


# 4. FUNCTION: DISPLAY STUDENT DETAILS

def display_student(roll, student):

    name = student["Name"]
    marks = student["Marks"]

    total, average = calculate_results(marks)

    print(
        f"Roll No: {roll} | Name: {name} | "
        f"Marks: {marks} | Total: {total} | Average: {average:.2f}"
    )


# 5. FUNCTION: ADD NEW STUDENT

def add_student(records, roll, name, marks):

    if roll in records:

        print("[ERROR] Roll Number already exists.")

    else:

        records[roll] = {
            "Name": name,
            "Marks": marks
        }

        print(
            f'[SUCCESS] Student "{name}" (Roll No: {roll}) '
            "added successfully."
        )


# 6. MENU-DRIVEN PROGRAM

while True:

    print("\n========================================")
    print("       STUDENT RECORDS MANAGEMENT SYSTEM")
    print("========================================")

    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("\nEnter choice (1-4): ")

    # OPTION 1: DISPLAY ALL STUDENTS

    if choice == "1":

        print("\n--- All Students Records ---")

        if len(students) == 0:

            print("No student records available.")

        else:

            for roll, info in students.items():

                display_student(roll, info)

            print("Total Students:", len(students))


    # OPTION 2: ADD NEW STUDENT

    elif choice == "2":

        print("\n--- Add New Student ---")

        roll = input("Enter Roll Number: ")

        name = input("Enter Student Name: ")

        marks = []

        print("Enter marks for 3 subjects:")

        for i in range(3):

            mark = int(input(f"Subject {i+1}: "))

            marks.append(mark)

        add_student(students, roll, name, marks)


    # OPTION 3: SEARCH STUDENT

    elif choice == "3":

        print("\n--- Search Student ---")

        roll = input("Enter Roll Number to search: ")

        student = students.get(roll)

        if student is not None:

            print("[FOUND] Student Record:")

            display_student(roll, student)

        else:

            print(
                f"[ERROR] No student found with Roll Number '{roll}'."
            )


    # OPTION 4: EXIT

    elif choice == "4":

        print("\nThank you for using the Student Records System. Goodbye!")

        break


    # INVALID CHOICE

    else:

        print("[ERROR] Invalid choice! Please enter a number between 1 and 4.")
