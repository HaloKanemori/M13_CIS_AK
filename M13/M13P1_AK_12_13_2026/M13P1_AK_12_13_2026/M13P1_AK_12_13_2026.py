
#M13P1: Student Dictionary

#Input
students = {
    "Smith": 90,
    "Jones": 85,
    "Brown": 78,
    "Adams": 95,
    "Baker": 88,
    "Clark": 92,
    "Davis": 80,
    "Evans": 87,
    "Green": 75,
    "Harris": 98
}

#Process
total_grade = 0.00
count = 0

for name in students:
    total_grade = total_grade + students[name]
    count = count + 1

class_average = total_grade / count

#Output
print()
print(f"{'Student Name':<20}{'Grade':>10}")
print("-" * 30)

for name in students:
    print(f"{name:<20}{students[name]:>10.2f}")

print("-" * 30)
print(f"{'Class Average':<20}{class_average:>10.2f}")
