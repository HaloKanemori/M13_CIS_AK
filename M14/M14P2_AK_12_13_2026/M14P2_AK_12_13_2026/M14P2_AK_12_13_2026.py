
#M14P2: Student Class & Tuition

#Class
class Student:

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    #Function to compute tuition
    def compute_tuition(self):

        if self.district_code == "I":
            cost_per_credit = 250.00
        else:
            cost_per_credit = 500.00

        tuition = self.credits * cost_per_credit

        return tuition


#Input
first_name = input("Enter student first name: ")
last_name = input("Enter student last name: ")
district_code = input("Enter district code (I or O): ").upper()
credits = int(input("Enter enrolled credits: "))

#Process
student1 = Student(first_name, last_name, district_code, credits)

tuition = student1.compute_tuition()

#Output
print()
print("Student First Name:", student1.first_name)
print("Student Last Name:", student1.last_name)
print("District Code:", student1.district_code)
print("Enrolled Credits:", student1.credits)
print("Tuition Owed:", f"${tuition:.2f}")
