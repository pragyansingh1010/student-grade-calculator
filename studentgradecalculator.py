marks = list(map(int, input("Enter marks (0-100): ").split()))

if not marks:
    print("Please enter at least one subject mark.")
    exit()

if any(mark < 0 or mark > 100 for mark in marks):
    print("Marks must be between 0 and 100.")
    exit()

total = sum(marks)
average = total / len(marks)
percentage = average

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

result = "Pass" if percentage >= 40 else "Fail"

print("\n===== STUDENT GRADE CALCULATOR =====")
print("Total Marks :", total)
print("Average     :", round(average, 2))
print("Percentage  :", round(percentage, 2), "%")
print("Grade       :", grade)
print("Result      :", result)
