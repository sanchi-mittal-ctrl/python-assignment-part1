raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]
cleaned_students =[]
for student in raw_students:
    # clean name
    name = student["name"].strip().title()
    # convert roll to integer
    roll = int(student["roll"])
    # convert marks_str to list of integers
    marks = [int(m) for m in student["marks_str"].split(",")]

    # name validation 
    valid =all(word.isalpha() for word in name.split())
    if valid:
        validity = "valid name"
    else:
        validity ="invalid name"
         # store cleaned data
    cleaned_students ={
        "name": name,
        "roll": roll,
        "marks": marks
    }
    print("===============================")
    print(f"Student : {name} ({validity})")
    print(f"Roll No. : {roll}")
    print(f"Marks : {marks}")
    print("===============================")


    if student["roll"] == 103:
       print("\nstudent with roll number 103 :")
       print("ALL CAPS :", student["name"].upper())
       print("lowercase:", student["name"].lower())
 
student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

#  part 1: Grade labels using a for loop
def get_grade(m):
    if m >= 90: return "A+"
    elif m >= 80: return "A"
    elif m >= 70: return "B"
    elif m >= 60: return "C"
    else: return "F"

for subject, mark in zip(subjects, marks):
    grade = get_grade(mark)
print(f"{subject:<12}: {mark:>3}  →  Grade {grade}")
     
# part 2 : Statistics
total = sum(marks)
average = round(total / len(marks), 2)

# zip lets us find the subject name alongside its mark
highest_marks, highest_subject = max(zip(marks, subjects), key=lambda x: x[1])
lowest_marks, lowest_subject = min(zip(marks, subjects), key=lambda x: x[1])

print(f"Total marks  : {total}")
print(f"Average      : {average}")
print(f"Highest      : {highest_subject} — {highest_marks}")
print(f"Lowest       : {lowest_subject} — {lowest_marks}")

# part 3: While loop marks-entry system
new_count = 0

while True:
    sub_name = input("Enter subject name (or 'done' to stop): ").strip()

    if sub_name.lower() == "done":
        break                          # exit condition

    if not sub_name:
        print("  ⚠  Subject name cannot be empty. Try again.")
        continue

    raw_mark = input(f"  Enter marks for {sub_name} (0–100): ").strip()

    # Validate: must be numeric
    if not raw_mark.isnumeric():
        print("  ⚠  Invalid input — please enter a number. Entry skipped.")
        continue

    mark_val = int(raw_mark)

    # Validate: must be within range
    if not (0 <= mark_val <= 100):
        print("  ⚠  Marks must be between 0 and 100. Entry skipped.")
        continue

    # Valid entry — add to lists
    subjects.append(sub_name)
    marks.append(mark_val)
    new_count += 1
    print(f"  ✓  Added {sub_name}: {mark_val}")

#  Summary after while loop
new_avg = round(sum(marks) / len(marks), 2)
print(f"\nNew subjects added : {new_count}")
print(f"Updated average    : {new_avg}")

#  Data
class_data=[
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

#  Compute averages and statuses 
results = []

for name, marks in class_data:
    avg    = round(sum(marks) / len(marks), 2)
    status = "Pass" if avg >= 60 else "Fail"
    results.append((name, avg, status))

#  Print formatted table
# f-string format spec  :<18  left-aligns in 18-char field
# :>7   right-aligns average in 7-char field
print(f"{'Name':<18}| Average | Status")
print("-" * 40)

for name, avg, status in results:
    print(f"{name:<18}| {avg:>7.2f}  | {status}")

#  Summary statistics 
passed = sum(1 for _, _, s in results if s == "Pass")
failed = sum(1 for _, _, s in results if s == "Fail")

# Topper: student with the highest average
topper_name, topper_avg, _ = max(results, key=lambda x: x[1])

# Class average: mean of each student's average
class_avg = round(sum(a for _, a, _ in results) / len(results), 2)

print(f"\nStudents passed  : {passed}")
print(f"Students failed  : {failed}")
print(f"Class topper     : {topper_name} ({topper_avg})")
print(f"Class average    : {class_avg}")

 # Raw essay 
essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

#   Strip whitespace 
clean_essay = essay.strip()
print("Step 1 – Stripped:\n", clean_essay)

# Title Case
print("\nStep 2 – Title Case:\n", clean_essay.title())

#  Count occurrences of "python" 
# clean_essay is already lowercase after strip(),
# so .count("python") catches all occurrences directly
python_count = clean_essay.count("python")
print(f'\nStep 3 – "python" count: {python_count}')

#  Replace "python" with "Python " 
# Using clean_essay (lowercase), so every "python" is found
replaced = clean_essay.replace("python", "Python ")
print("\nStep 4 – Replaced:\n", replaced)

#   Split on ". " to get sentences 
# Splitting on ". " (period + space) keeps punctuation
# attached to the sentence that ends with it
sentences = clean_essay.split(". ")
print("\nStep 5 – Sentence list:\n", sentences)

#  Print numbered sentences
# enumerate starts at 1; add "." only if missing
print("\nStep 6 – Numbered sentences:")
for i, sentence in enumerate(sentences, start=1):
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")