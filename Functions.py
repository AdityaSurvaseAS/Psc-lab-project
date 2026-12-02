students = [
    {"id": 1, "name": "Aman", "marks": 85},
    {"id": 2, "name": "Riya", "marks": 72},
    {"id": 3, "name": "Karan", "marks": 91}
]


def new_id(students):
    largest = 0
    for student in students:
        if student["id"] > largest:
            largest = student["id"]
    return largest + 1


def add(students, name, marks):
    student = {"id": new_id(students), "name": name, "marks": marks}
    students.append(student)
    return student


def find(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def update(students, student_id, marks):
    student = find(students, student_id)
    if student:
        student["marks"] = marks
    return student


def delete(students, student_id):
    student = find(students, student_id)
    if student:
        students.remove(student)
        return True
    return False
