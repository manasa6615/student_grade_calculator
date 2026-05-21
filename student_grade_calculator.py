marks = []
for i in range(1,6):
    mark = float(input(f"Enter the marks for subject {i}: "))
    marks.append(mark)
average = sum(marks) / len(marks)
print(f"\n Average marks: {average}")
if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
elif average >= 70:
    print("Grade: C")
elif average >= 60:
    print("Grade: D")
else:
    print("Grade: F")
    