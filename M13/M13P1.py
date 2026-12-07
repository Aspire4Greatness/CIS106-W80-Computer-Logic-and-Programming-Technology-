
students = {"Mike": 85, "Perry": 92, "Jimmy": 78, "Wanda": 88, "Rick": 70}

print(f"{'Name':<10}{'Grade':>10}")

total = 0
studentNum = len(students)
for name in students:
    print(f"{name:<10}{students[name]:>7}")
    total += students[name]

avg = total / studentNum

print()
print("Class average:", round(avg, 2))












