import os

TR = os.environ.get("PYTHONCITY_LANG") == "tr"

# Minimum score required for each letter grade.
grades = (
    (85, "A"), (80, "A-"), (75, "B+"), (70, "B"), (66, "B-"),
    (63, "C+"), (59, "C"), (56, "C-"), (53, "D+"), (50, "D"),
    (35, "D-"), (0, "F"),
)

def read_note(prompt):
    while True:
        try:
            note = int(input(prompt))
            if 0 <= note <= 100:
                return note
        except ValueError:
            pass
        print("0 ile 100 arasında bir tam sayı girin." if TR else "Enter a whole-number grade from 0 to 100.")

midtermNote = read_note("Vize notu: " if TR else "Midterm Note: ")
finalNote = read_note("Final notu: " if TR else "Final Note: ")
homeworkNote = read_note("Ödev notu: " if TR else "Homework or More Note: ")

# Assuming weights are 30% midterm, 50% final, 20% homework
totalNote = round(midtermNote * 0.30 + finalNote * 0.50 + homeworkNote * 0.20)

for minimum, grade in grades:
    if totalNote >= minimum:
        print(grade)
        break
