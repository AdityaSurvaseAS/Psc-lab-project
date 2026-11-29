from Functions import new_id, add, find, update, delete, students

while True:
    print("===== STUDENT RECORD MANAGER =====")
    print("1. Add student")
    print("2. Find student")
    print("3. Update marks")
    print("4. Delete student")
    print("5. Display all students")
    print("6. Exit")

    choice = input("enter choice: ")
    if not choice.isdigit():
        print("please enter a valid number")
        continue
    choice = int(choice)

    if choice == 1:
        name = input("enter name: ")
        while True:
            marks = input("enter marks (0-100): ")
            if marks.isdigit() and 0 <= int(marks) <= 100:
                marks = int(marks)
                break
            print("marks must be a number between 0 and 100")
        student = add(students, name, marks)
        print("student added successfully with id", student["id"])

    elif choice == 2:
        while True:
            student_id = input("enter id: ")
            if student_id.isdigit():
                student_id = int(student_id)
                break
            print("please enter a valid id")
        result = find(students, student_id)
        if result:
            print("student found", result)
        else:
            print("not found")

    elif choice == 3:
        while True:
            student_id = input("enter id: ")
            if student_id.isdigit():
                student_id = int(student_id)
                break
            print("please enter a valid id")
        while True:
            marks = input("enter updated marks (0-100): ")
            if marks.isdigit() and 0 <= int(marks) <= 100:
                marks = int(marks)
                break
            print("marks must be a number between 0 and 100")
        result = update(students, student_id, marks)
        if result:
            print("updated")
        else:
            print("not updated")

    elif choice == 4:
        while True:
            student_id = input("enter id: ")
            if student_id.isdigit():
                student_id = int(student_id)
                break
            print("please enter a valid id")
        if delete(students, student_id):
            print("successfully deleted")
        else:
            print("no student found")

    elif choice == 5:
        for student in students:
            print("id", student["id"])
            print("name", student["name"])
            print("marks", student["marks"])
            print("---")

    elif choice == 6:
        print("exiting..")
        break

    else:
        print("invalid input")