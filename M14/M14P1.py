#Watch the video on creating a simple class. Create the class in the video and test it to make sure
#it works.
#Add a method to the class that accepts a bonus rate for the employee. It should then compute
#the employee bonus of rate x salary and return this value. Demonstrate this method works by
#entering a bonus rate and displaying the bonus. 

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

emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'User', 60000)
emp_3 = Employee('Spongebob', 'Squarepants', 200)

rate = float(input("Enter bonus rate as decimal: "))

print(emp_1.fullname(), " ",emp_1.email)
print(f"{emp_1.fullname()} bonus: ${emp_1.bonus(rate):.2f}\n")

print(emp_2.fullname(), " ",emp_2.email)
print(f"{emp_2.fullname()} bonus: ${emp_2.bonus(rate):.2f}\n")

print(emp_3.fullname(), " ",emp_3.email)
print(f"{emp_3.fullname()} bonus: ${emp_3.bonus(rate):.2f}\n")

