from Functions import add, find, update, delete, students, new_id


while True:
    print("===== STUDENT RECORD MANAGER =====")
    print("1. Add student")
    print("2. Find student")
    print("3. Update marks")
    print("4. Delete student")
    print("5. Display all students")
    print("6. Exit")

    choice = input("enter choice: ")

    if choice == "1":
        name = input("enter name: ")
        while True:
            try:
                marks = int(input("enter marks (0-100): "))
                if 0 <= marks <= 100:
                    break
                print("marks must be between 0 and 100")
            except ValueError:
                print("invalid input")
        student = add(students, name, marks)
        print("student added successfully with id", student["id"])

    elif choice == "2":
        try:
            student_id = int(input("enter id: "))
        except ValueError:
            print("invalid input")
            continue
        result = find(students, student_id)
        if result:
            print("student found", result)
        else:
            print("not found")

    elif choice == "3":
        if not students:
            print("there are no students to update")
            continue

        while True:
            try:
                student_id = int(input("enter an existing id: "))
                if find(students, student_id):
                    break
            except ValueError:
                print("invalid input")

        while True:
            try:
                marks = int(input("enter updated marks (0-100): "))
                if 0 <= marks <= 100:
                    break
                print("marks must be between 0 and 100")
            except ValueError:
                print("invalid input")

        update(students, student_id, marks)
        print("updated")

    elif choice == "4":
        if not students:
            print("there are no students to delete")
            continue

        while True:
            try:
                student_id = int(input("enter an existing id: "))
                if delete(students, student_id):
                    print("successfully deleted")
                    break
            except ValueError:
                print("invalid input")

    elif choice == "5":
        for student in students:
            print("id", student["id"])
            print("name", student["name"])
            print("marks", student["marks"])
            print("---")

    elif choice == "6":
        print("exiting..")
        break

    else:
        print("invalid input")