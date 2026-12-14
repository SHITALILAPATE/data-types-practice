"""marks_tracker.py - small app using lists, tuples and basic data types.

Each student is a TUPLE: (name, marks_list). The class is a LIST of tuples.
Run:  python src/marks_tracker.py
"""

students = [
    ("Asha",  [78, 85, 92]),
    ("Ravi",  [55, 62, 48]),
    ("Meera", [90, 88, 95]),
    ("Shital", [82, 79, 91]),
]

def average(marks):
    return sum(marks) / len(marks)

def grade(avg):
    if avg >= 90: return "A"
    if avg >= 75: return "B"
    if avg >= 60: return "C"
    return "D"

def summarise(student):
    """Takes a (name, marks) tuple and returns a (name, average, grade) tuple."""
    name, marks = student
    avg = average(marks)
    return name, round(avg, 1), grade(avg)

print("=== Marks Tracker ===")
print(f"{'Name':<10}{'Average':>8}{'Grade':>7}")
print("-" * 25)
results = [summarise(s) for s in students]
for name, avg, g in sorted(results, key=lambda r: r[1], reverse=True):
    print(f"{name:<10}{avg:>8}{g:>7}")

best_name, best_avg, _ = max(results, key=lambda r: r[1])
print(f"\nTop student: {best_name} with {best_avg}")

all_marks = [m for _, marks in students for m in marks]
print(f"Class average: {average(all_marks):.1f} | highest mark: {max(all_marks)} | lowest mark: {min(all_marks)}")
print("Students needing help (average < 60):", [n for n, a, _ in results if a < 60])

# Add a new student from the keyboard if run interactively
try:
    answer = input("\nAdd a student? (y/n): ").strip().lower()
except EOFError:
    answer = "n"
if answer == "y":
    new_name = input("Name: ").strip()
    raw = input("Three marks separated by spaces: ").split()
    new_marks = [int(m) for m in raw]
    students.append((new_name, new_marks))
    print("Added:", summarise(students[-1]))
