books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
]
library_categories = set()

for book in books:
    library_categories.add(book[3])

student_wishlist = {
    "AI",
    "Cloud Computing",
    "Robotics",
    "Cybersecurity"
}


while True:

    print("\n========================================")
    print("       LIBRARY BOOK & CATEGORY MANAGER")
    print("========================================")

    print("\nSelect an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":

        print("\n--- Current Library Catalog (Fixed Records) ---")

        for i, book in enumerate(books, start=1):

            title, author, year, category = book

            print(f'{i}. "{title}" by {author} ({year}) | Genre: {category}')

        print("Total Books:", len(books))


    elif choice == "2":

        print("\n--- Add New Book Record ---")

        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        year = input("Enter publication year: ").strip()
        category = input("Enter category/genre: ").strip()

        if title == "" or author == "" or year == "" or category == "":
            print("[ERROR] All fields are required.")

        else:
            new_book = (title, author, year, category)

            books.append(new_book)

            library_categories.add(category)

            print(f'\n[SUCCESS] "{title}" added as an immutable catalog record.')
            print(f'[INFO] Category set updated with: "{category}"')


    elif choice == "3":

        print("\n--- Unique Categories Available in Library (Set) ---")

        if len(library_categories) == 0:
            print("No categories available.")

        else:
            for category in sorted(library_categories):
                print("-", category)

        print("Total Unique Genres:", len(library_categories))


    elif choice == "4":

        print("\n--- Add Category to Student Wishlist ---")

        category = input("Enter requested category: ").strip()

        if category == "":
            print("[ERROR] Category cannot be empty.")

        elif category in student_wishlist:
            print("[INFO] Category already exists in wishlist.")

        else:
            student_wishlist.add(category)
            print(f'[SUCCESS] "{category}" added to student wishlist.')


    elif choice == "5":

        print("\n--- CATEGORY GAP ANALYSIS ---")

        print("\nLibrary Categories:")
        print(library_categories)

        print("\nStudent Wishlist:")
        print(student_wishlist)

        common_categories = library_categories.intersection(student_wishlist)

        missing_categories = student_wishlist.difference(library_categories)

        all_categories = library_categories.union(student_wishlist)

        print("\n1. Intersection (Already Available):")
        print(common_categories)

        print("\n2. Difference (Missing Categories):")
        print(missing_categories)

        print("\n3. Union (All Unique Categories):")
        print(all_categories)

        print("\n--- Analysis Summary ---")
        print("Available Requested Categories:", len(common_categories))
        print("Missing Requested Categories:", len(missing_categories))
        print("Total Unique Categories:", len(all_categories))


    elif choice == "6":

        print("\nThank you for using Library Book Manager!")
        print("Exiting program...")
        break

    else:
        print("\n[ERROR] Invalid choice! Please enter a number between 1 and 6.")
