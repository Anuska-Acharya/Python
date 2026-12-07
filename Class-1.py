
# Dictionary to store student information
students = [
    {"name": "Anuska", "roll-no": 10, "department": "Computer",
     "marks": {"Maths": 90, "Science": 95, "English": 89}},

    {"name": "Sarthak", "roll-no": 1, "department": "Civil",
     "marks": {"Maths": 80, "Science": 92, "English": 86}},

    {"name": "Durga", "roll-no": 2, "department": "Mechanical",
     "marks": {"Maths": 79, "Science": 95, "English": 76}},

    {"name": "Krishna", "roll-no": 3, "department": "Electronics",
     "marks": {"Maths": 96, "Science": 89, "English": 78}}
]


# Function to calculate grade based on average
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Function to calculate total, average and grade
def calculate_performance(students):
    for student in students:
        total = sum(student["marks"].values())
        average = total / len(student["marks"])

        student["total"] = total
        student["average"] = average
        student["grade"] = calculate_grade(average)


# Calculate performance of all students
calculate_performance(students)


# Finding the student with the highest average marks
topper = students[0]

for student in students:
    if student["average"] > topper["average"]:
        topper = student


# Calculate overall class average
class_total = 0

for student in students:
    class_total += student["average"]

class_average = class_total / len(students)


# User-defined function to display student performance
def display_performance(students):
    print("\n========== STUDENT PERFORMANCE ==========")

    for student in students:
        print("\nName:", student["name"])
        print("Roll Number:", student["roll-no"])
        print("Department:", student["department"])
        print("Marks:", student["marks"])
        print("Total Marks:", student["total"])
        print("Average Marks:", round(student["average"], 2))
        print("Grade:", student["grade"])


# Display all student records
display_performance(students)


# Display topper and class average
print("\n========== CLASS SUMMARY ==========")

print("Topper:", topper["name"])
print("Highest Average:", round(topper["average"], 2))
print("Overall Class Average:", round(class_average, 2))
