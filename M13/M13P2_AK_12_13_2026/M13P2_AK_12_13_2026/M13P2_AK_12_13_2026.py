
#M13P2: Student Dictionary, Three Grades

#Function
def compute_averages(students):
    student_averages = {}

    exam1_total = 0.00
    exam2_total = 0.00
    exam3_total = 0.00

    count = 0

    for name in students:
        exam1_total = exam1_total + students[name][0]
        exam2_total = exam2_total + students[name][1]
        exam3_total = exam3_total + students[name][2]

        total = (
            students[name][0]
            + students[name][1]
            + students[name][2]
        )

        average = total / 3

        student_averages[name] = average

        count = count + 1

    class_averages = [
        exam1_total / count,
        exam2_total / count,
        exam3_total / count
    ]

    return student_averages, class_averages


#Input
students = {
    "Smith": [90, 85, 92],
    "Jones": [85, 88, 90],
    "Brown": [78, 82, 80],
    "Adams": [95, 92, 98],
    "Baker": [88, 90, 85],
    "Clark": [92, 95, 90],
    "Davis": [80, 78, 85],
    "Evans": [87, 89, 91],
    "Green": [75, 80, 78],
    "Harris": [98, 95, 100]
}

# Process
student_averages, class_averages = compute_averages(students)

# Output
print()
print(
    f"{'Student Name':<18}"
    f"{'Exam 1':>10}"
    f"{'Exam 2':>10}"
    f"{'Exam 3':>10}"
    f"{'Average':>10}"
)

print("-" * 58)

for name in students:
    print(
        f"{name:<18}"
        f"{students[name][0]:>10.2f}"
        f"{students[name][1]:>10.2f}"
        f"{students[name][2]:>10.2f}"
        f"{student_averages[name]:>10.2f}"
    )

print("-" * 58)

print()
print("Class Exam Averages:")
print("Exam 1:", f"{class_averages[0]:.2f}")
print("Exam 2:", f"{class_averages[1]:.2f}")
print("Exam 3:", f"{class_averages[2]:.2f}")
