
students = {"Mike": [85,90,88], 
            "Perry": [92, 92,92], 
            "Jimmy": [78,83,98], 
            "Wanda": [88,93,99], 
            "Rick": [70,80,88]}

def studentAvgs(students):
    avgs = {}
    for name in students:
        avgs[name] = round(sum(students[name]) / 3,2)

    return avgs
        
def examAvgs(students):
    exam1 = 0.0
    exam2 = 0.0
    exam3 = 0.0
    for name in students:
        exam1 = exam1 +  float(students[name][0])
        exam2 = exam2 + float(students[name][1])
        exam3 = exam3 + float(students[name][2])
    exam1 = exam1/ len(students)
    exam2 = exam2/ len(students)
    exam3 = exam3/ len(students)
    return exam1, exam2, exam3
        
    

e1,e2,e3 = examAvgs(students)

averages = studentAvgs(students)

print(f"{"Name":<7}{"Averages":>10}")
for name in averages:
    print(f"{name:<5}{averages[name]:>10}")
print(f"exam 1 average: {e1:>2} \nexam 2 average: {e2:>2} \nExam 3 average: {e3:>2}")

