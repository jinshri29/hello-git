# Keep asking until the marks are valid
marks = input("Marks out of 100: ").strip()

while True:
    if marks.lstrip("-").isdigit() and 0 <= int(marks) <= 100:
        break
    print("Try again: a whole number from 0 to 100.")
    marks = input("Marks out of 100: ").strip()

print(f"Thanks, recorded {int(marks)} marks.")
