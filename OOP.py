def file_manager():
    filename = input("Enter filename: ")

    # STEP 1: Try opening the file
    try:
        file = open(filename, "r+")
        print("✅ File opened successfully.")

    except FileNotFoundError:
        choice = input("File not found. Create new file? (yes/no): ").lower()
        if choice != "yes":
            print("❌ Operation cancelled.")
            return

        # STEP 2: Create and open the file
        file = open(filename, "w+")
        print("✅ New file created and opened.")

    # STEP 3: Choose operation
    print("\nChoose an action:")
    print("1. Read file")
    print("2. Edit (overwrite)")
    print("3. Append")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        file.seek(0)
        print("\n📖 File content:")
        print(file.read())

    elif choice == "2":
        file.seek(0)
        file.truncate()
        file.write(input("Enter new content:\n"))
        print("✏️ File overwritten successfully.")

    elif choice == "3":
        file.seek(0, 2)
        file.write("\n" + input("Enter text to append:\n"))
        print("➕ Content appended successfully.")

    else:
        print("❌ Invalid choice.")

    # STEP 4: Close the file
    file.close()
    print("🔒 File closed safely.")


# Run program
file_manager()
