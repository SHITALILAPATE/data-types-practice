"""data_types.py - a tour of Python's basic data types."""

print("=== 1. Basic data types ===")
name = "Shital"          # str
age = 20                 # int
height_m = 1.62          # float
is_student = True        # bool
nothing = None           # NoneType
complex_num = 2 + 3j     # complex

for label, value in [
    ("name", name), ("age", age), ("height_m", height_m),
    ("is_student", is_student), ("nothing", nothing), ("complex_num", complex_num),
]:
    print(f"{label:<12} = {value!r:<10} type: {type(value).__name__}")

print("\n=== 2. Type conversion (casting) ===")
print("int('42') + 8     =", int("42") + 8)
print("float('3.5') * 2  =", float("3.5") * 2)
print("str(100) + ' pts' =", str(100) + " pts")
print("bool(0), bool('hi') =", bool(0), bool("hi"))
print("int(7.9)          =", int(7.9), "(cuts the decimal, does not round)")
print("round(7.9)        =", round(7.9))

print("\n=== 3. Strings are sequences ===")
word = "Python"
print("First letter :", word[0])
print("Last letter  :", word[-1])
print("Slice [0:3]  :", word[0:3])
print("Upper / lower:", word.upper(), word.lower())
print("Length       :", len(word))

print("\n=== 4. Mutable vs immutable ===")
text = "cat"
# text[0] = "b"   # would fail: strings are immutable
print("Strings cannot be changed in place. New string:", "b" + text[1:])

print("\n=== 5. Checking types ===")
for item in (10, 10.0, "10", [10], (10,), {10}, {"ten": 10}):
    print(f"{item!r:<12} -> {type(item).__name__:<6} | is it a number? {isinstance(item, (int, float))}")
