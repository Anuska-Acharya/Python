
# Import defaultdict from collections module
from collections import defaultdict

# List of dictionaries to store student information
students = [
    {"name": "Anuska", "roll-no": 10, "department": "Computer"},
    {"name": "Sarthak", "roll-no": 1, "department": "Civil"},
    {"name": "Durga", "roll-no": 2, "department": "Mechanical"},
    {"name": "Krishna", "roll-no": 3, "department": "Computer"},
    {"name": "Prakriti", "roll-no": 4, "department": "Civil"},
    {"name": "Sulochana", "roll-no": 5, "department": "Computer"},
    {"name": "Krishal", "roll-no": 6, "department": "Electronics"},
    {"name": "Aayush", "roll-no": 7, "department": "Mechanical"}
]


# Function to group students according to departments
def group_students(students):

    # Creating dictionary using defaultdict
    dept_students = defaultdict(list)

    # Grouping students according to their departments
    for student in students:
        dept = student["department"]
        dept_students[dept].append(student)

    # Displaying students in each department
    print("\n========== STUDENT DETAILS BY DEPARTMENT ==========")

    for dept, records in dept_students.items():

        print("\nDepartment:", dept)

        for student in records:
            print("Name:", student["name"],
                  "| Roll Number:", student["roll-no"])

    # Counting students in each department
    print("\n========== DEPARTMENT-WISE STUDENT COUNT ==========")

    for dept, records in dept_students.items():
        print(dept, ":", len(records), "students")

    # Finding department with highest number of students
    highest = max(dept_students, key=lambda dept: len(dept_students[dept]))

    print("\nDepartment with Highest Number of Students:", highest)
    print("Total Students:", len(dept_students[highest]))


# Function calling
group_students(students)
