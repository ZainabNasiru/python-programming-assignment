def get_grade(score):
    if 70 <= score <= 100:
        return "A", 5
    elif 60 <= score <= 69:
        return "B", 4
    elif 50 <= score <= 59:
        return "C", 3
    elif 45 <= score <= 49:
        return "D", 2
    elif 40 <= score <= 44:
        return "E", 1
    else:
        return "F", 0


courses = []
total_points = 0
total_units = 0

print("\n--- GPA Calculator ---")

num_courses = int(input("How many courses? "))

for _ in range(num_courses):
    name = input("\nCourse name: ")
    score = int(input("Score: "))
    unit = int(input("Credit unit: "))

    grade, point = get_grade(score)

    courses.append((name, score, unit, grade))

    total_points += point * unit
    total_units += unit

    print(f"Grade: {grade}")

gpa = total_points / total_units if total_units != 0 else 0

print("\n--- Summary ---")
for c in courses:
    print(c[0], "| Score:", c[1], "| Unit:", c[2], "| Grade:", c[3])

print("\nFinal GPA =", round(gpa, 2))