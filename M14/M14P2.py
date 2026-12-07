#2. Create a student class. This class should consist of student first name, student last name, district
#code (I or O) and enrolled credits. Create a method to compute tuition owed. Tuition owed
#should be enrolled credits times $250.00 per credit hour for in district students (district code of
#I) and or times $500.00 per credit hour for out of district students (district code of anything
#other than I). Test the class by instantiating the object and adding data.

class Student:
    def __init__(self, first, last, code, credits):
        self.first = first
        self.last = last
        self.code = code
        self.credits = credits

    def tuition(self):
        if self.code == "I":
            return self.credits * 250.00
        else:
            return self.credits * 500.00

student1 = Student("Squidward", "Tentacles", "I", 12)
student2 = Student("Larry", "TheLobster", "O", 9)
student3 = Student(input("first name: "), input("last name: "), input("code: "), int(input("credits: ")))
for student in [student1, student2, student3]:
    print(student.first, student.last, "District:", student.code, "Credits:", student.credits)
    print("Tuition owed: $" + format(student.tuition(), ",.2f"))








