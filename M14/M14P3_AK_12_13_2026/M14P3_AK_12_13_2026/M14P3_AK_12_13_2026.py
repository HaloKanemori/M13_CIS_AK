
#M14P3: Student Class Using a Dictionary

#Dictionary for tuition rates
tuition_rates = {
    "I": 250.00,
    "O": 500.00,
    "X": 800.00,
    "G": 250.00
}


#Class
class Student:

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    #Function to compute tuition
    def compute_tuition(self):

        cost_per_credit = tuition_rates[self.district_code]

        tuition = self.credits * cost_per_credit

        return tuition


#"Input"
student1 = Student("John", "Smith", "I", 12)
student2 = Student("Mary", "Jones", "O", 10)
student3 = Student("James", "Brown", "X", 12)
student4 = Student("Sarah", "Adams", "G", 15)

#Process
tuition1 = student1.compute_tuition()
tuition2 = student2.compute_tuition()
tuition3 = student3.compute_tuition()
tuition4 = student4.compute_tuition()

#Output
print("Student Tuition Report")
print("-" * 30)

print("Name:", student1.first_name, student1.last_name)
print("District Code:", student1.district_code)
print("Credits:", student1.credits)
print("Tuition:", f"${tuition1:.2f}")
print()

print("Name:", student2.first_name, student2.last_name)
print("District Code:", student2.district_code)
print("Credits:", student2.credits)
print("Tuition:", f"${tuition2:.2f}")
print()

print("Name:", student3.first_name, student3.last_name)
print("District Code:", student3.district_code)
print("Credits:", student3.credits)
print("Tuition:", f"${tuition3:.2f}")
print()

print("Name:", student4.first_name, student4.last_name)
print("District Code:", student4.district_code)
print("Credits:", student4.credits)
print("Tuition:", f"${tuition4:.2f}")

print("-" * 30)
