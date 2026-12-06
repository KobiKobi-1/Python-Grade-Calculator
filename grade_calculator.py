
# Student Grade Calculator

def calculate_average(grades):
    return sum(grades) / len(grades)

def letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

grades = []

for i in range(3):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

average = calculate_average(grades)

print(f"Average: {average:.2f}%")
print(f"Letter Grade: {letter_grade(average)}")
