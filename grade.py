marks = input("Marks out of 100: ").strip()

try:
    n = int(marks)
except ValueError:
    print("Please type a whole number.")
else:
    if n < 0 or n > 100:
        print("Marks must be between 0 and 100.")
    else:
        if n >= 90:
            grade = "A"
        elif n >= 80:
            grade = "B"
        elif n >= 70:
            grade = "C"
        elif n >= 60:
            grade = "D"
        else:
            grade = "F"
        print(f"{n} marks: grade {grade}")
