
def main():
    print("\n  =============================================")
    print("       Welcome to the Library Management System  ")
    print("  =============================================")

    while True:
        print("\n  -------- Main Menu --------")
        print("  1. Display All Books")
        print("  2. Add a New Book")
        print("  3. Issue a Book")
        print("  4. Return a Book")
        print("  5. View Issued Books")
        print("  6. Search a Book")
        print("  7. Fine Policy Info")
        print("  8. Exit")
        print("  ---------------------------")
        choice = input("  Enter your choice (1-8): ").strip()

        if choice == '1':
            library.display_all_books()

        elif choice == '2':
            library.add_book()

        elif choice == '3':
            library.issue_book()

        elif choice == '4':
            library.return_book()

        elif choice == '5':
            library.view_issued_books()

        elif choice == '6':
            library.search_book()

        elif choice == '7':
            library.fine_notice()

        elif choice == '8':
            print("\n  Thank you for using the Library System. Goodbye!\n")
            break

        else:
            print("\n  [ERROR] Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
