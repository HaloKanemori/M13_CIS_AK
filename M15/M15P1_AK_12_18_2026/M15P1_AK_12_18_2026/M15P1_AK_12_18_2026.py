
#M15P1: Employee & Manager, Inheritance

#Base Class
class Employee:

    def __init__(self, last_name, salary):
        self.last_name = last_name
        self.salary = salary

    #Function to compute employee bonus
    def compute_bonus(self, bonus_rate):
        bonus = self.salary * bonus_rate
        return bonus


#Derived Class
class Manager(Employee):

    def compute_long_term_bonus(self):
        long_term_bonus = self.salary * 0.40
        return long_term_bonus


#Input
employee1 = Employee("Smith", 50000.00)
employee2 = Employee("Jones", 60000.00)

manager1 = Manager("Brown", 90000.00)
manager2 = Manager("Adams", 100000.00)

bonus_rate = 0.10

#Process
employee_bonus1 = employee1.compute_bonus(bonus_rate)
employee_bonus2 = employee2.compute_bonus(bonus_rate)

manager_bonus1 = manager1.compute_long_term_bonus()
manager_bonus2 = manager2.compute_long_term_bonus()

#Output
print("Employee and Manager Bonus Report")
print("-" * 30)

print("Employee:", employee1.last_name)
print("Salary:", f"${employee1.salary:.2f}")
print("Bonus:", f"${employee_bonus1:.2f}")
print()

print("Employee:", employee2.last_name)
print("Salary:", f"${employee2.salary:.2f}")
print("Bonus:", f"${employee_bonus2:.2f}")
print()

print("Manager:", manager1.last_name)
print("Salary:", f"${manager1.salary:.2f}")
print("Long Term Bonus:", f"${manager_bonus1:.2f}")
print()

print("Manager:", manager2.last_name)
print("Salary:", f"${manager2.salary:.2f}")
print("Long Term Bonus:", f"${manager_bonus2:.2f}")

print("-" * 30)
