class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    def bonus(self, rate):
        return rate * self.pay

class Manager(Employee):
    def long_term_bonus(self):
        return 0.40 * self.pay

emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'User', 60000)
emp_3 = Employee('Spongebob', 'Squarepants', 200)

mgr_1 = Manager('Eugene', 'Krabs', 90000)
mgr_2 = Manager('Larry', 'Lobster', 120000)

rate = float(input("Enter bonus rate as decimal: "))

print("--- Employees ---")
for emp in (emp_1, emp_2, emp_3):
    print(emp.fullname(), " ", emp.email)
    print(f"{emp.fullname()} bonus: ${emp.bonus(rate):.2f}\n")

print("--- Managers ---")
for mgr in (mgr_1, mgr_2):
    print(mgr.fullname(), " ", mgr.email)
    print(f"{mgr.fullname()} bonus: ${mgr.bonus(rate):.2f}")
    print(f"{mgr.fullname()} long term bonus: ${mgr.long_term_bonus():.2f}\n")
    
    