
#M14P1: Employee Class & Bonus

#Class
class Employee:

    def __init__(self, last_name, salary):
        self.last_name = last_name
        self.salary = salary

    #Function to compute employee bonus
    def compute_bonus(self, bonus_rate):
        bonus = self.salary * bonus_rate
        return bonus


#Input
last_name = input("Enter employee last name: ")
salary = float(input("Enter employee salary: "))
bonus_rate = float(input("Enter bonus rate as a decimal: "))

#Process
employee1 = Employee(last_name, salary)

bonus = employee1.compute_bonus(bonus_rate)

#Output
print()
print("Employee Last Name:", employee1.last_name)
print("Employee Salary:", f"${employee1.salary:.2f}")
print("Bonus Rate:", f"{bonus_rate:.2%}")
print("Employee Bonus:", f"${bonus:.2f}")
