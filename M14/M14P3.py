#3. Modify problem 2 to use a dictionary for the district code pair. Make sure it works. Expand the
#dictionary to include X for international students whose tuition is $800.00 per credit hour and G
#for reciprocity students whose tuition the same as an I student. instantiate at least one student
#of each district code.
#Some colleges have reciprocity agreements where a student from another school can take
#classes at in district rates. This usually applies to classes not offered by the home college. Harper
#does not have a commercial truck driver program for example.

class Student:
    def __init__(self, first, last, code, credits):
        self.first = first
        self.last = last
        self.code = code
        self.credits = credits

    def tuition(self):
        if self.code == "I" or "G":
            return self.credits * 250.00
        elif self.code == "X":
            return self.credits*800
        else:
            return self.credits * 500.00

student1 = Student("Squidward", "Tentacles", "I", 12)
student2 = Student("Larry", "TheLobster", "O", 9)
student3 = Student("Sandy", "Cheeks", "X", 20)
student4 = Student("Eugene", "Krabs", "G", 3)
enrolled = {student1,student2,student3, student4}
for student in enrolled:
    print(student.first, student.last, "District:", student.code, "Credits:", student.credits)
    print("Tuition owed: $" + format(student.tuition(), ",.2f"),"\n")


