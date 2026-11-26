students = {
    "101": {
        "Name": "Aman",
        "Branch": "BCA AI",
        "Semester": 1,
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Branch": "BCA AI",
        "Semester": 1,
        "Marks": [92, 88, 95]
    },

    "103": {
        "Name": "Karan",
        "Branch": "BCA AI",
        "Semester": 1,
        "Marks": [74, 80, 82]
    }
}

while True:

    print("\n==========================================")
    print("     STUDENT INFORMATION MANAGEMENT SYSTEM")
    print("==========================================")

    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":

        print("\n--- Enrolled Student Records ---")

        if len(students) == 0:
            print("No student records available.")

        else:
            for roll, details in students.items():

                print(f"\nRoll No: {roll} | Name: {details['Name']} | Branch: {details['Branch']}")
                print(f"Sem: {details['Semester']} | Marks: {details['Marks']}")

            print("\nTotal Enrolled Students:", len(students))

    elif choice == "2":

        roll = input("Enter Roll Number to search: ")

        student = students.get(roll)

        if student is not None:

            print(f"\n[FOUND] Record for Roll No: {roll}")
            print("Name   :", student["Name"])
            print("Branch :", student["Branch"])
            print("Semester:", student["Semester"])
            print("Marks  :", student["Marks"])

        else:
            print("[ERROR] Student record not found.")

    elif choice == "3":

        print("\n--- Register New Student ---")

        roll = input("Enter Roll Number: ")

        if roll in students:

            print("[ERROR] Roll Number already exists!")

        else:

            name = input("Enter Student Name: ")
            branch = input("Enter Branch (e.g. BCA AI): ")
            semester = input("Enter Semester: ")

            marks = []

            print("Enter marks obtained in 3 subjects:")

            for i in range(3):

                mark = int(input(f"Subject {i+1}: "))
                marks.append(mark)

            students[roll] = {
                "Name": name,
                "Branch": branch,
                "Semester": int(semester),
                "Marks": marks
            }

            print(f"\n[SUCCESS] Student '{name}' (Roll No: {roll}) registered successfully.")

    elif choice == "4":

        roll = input("Enter Roll Number to update: ")

        if roll in students:

            print(f"\nCurrent details for Roll No: {roll}")

            print("1. Branch")
            print("2. Semester")

            field = input("Choose field to update (1 for Branch, 2 for Semester): ")

            if field == "1":

                new_branch = input("Enter new branch: ")

                students[roll]["Branch"] = new_branch

                print(f"[SUCCESS] Branch updated to '{new_branch}'.")

            elif field == "2":

                new_semester = input("Enter new semester: ")

                students[roll]["Semester"] = int(new_semester)

                print(f"[SUCCESS] Semester updated to '{new_semester}'.")

            else:

                print("[ERROR] Invalid field selection.")

        else:

            print("[ERROR] Student record not found.")


    elif choice == "5":

        roll = input("Enter Roll Number for Academic Performance: ")

        if roll in students:

            student = students[roll]

            marks = student["Marks"]

            total = sum(marks)

            average = total / len(marks)

            percentage = (total / (len(marks) * 100)) * 100

            if percentage >= 40:
                result = "PASS"
            else:
                result = "FAIL"

            print("\n" + "=" * 15 + " ACADEMIC REPORT " + "=" * 15)

            print(f"Student Name : {student['Name']} (Roll: {roll})")
            print("Subject Marks:", marks)
            print(f"Total Marks  : {total} / {len(marks) * 100}")
            print(f"Average Marks: {average:.2f}%")
            print(f"Final Result : {result}")

            print("=" * 48)

        else:

            print("[ERROR] Student record not found.")


    elif choice == "6":

        roll = input("Enter Roll Number to delete: ")

        deleted_student = students.pop(roll, None)

        if deleted_student is not None:

            print(f"\n[SUCCESS] Record for '{deleted_student['Name']}' (Roll No: {roll}) deleted successfully.")

        else:

            print("[ERROR] Student record not found.")

    elif choice == "7":

        print("\nThank you for using Student Information System.")
        print("Goodbye!")

        break


    else:

        print("[ERROR] Invalid choice! Please enter a number between 1 and 7.")
