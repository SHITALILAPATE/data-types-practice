"""lists_demo.py - everything a beginner should know about lists."""

print("=== 1. Creating and reading lists ===")
fruits = ["apple", "banana", "mango"]
mixed = [1, "two", 3.0, True]
print("fruits:", fruits)
print("mixed :", mixed)
print("first :", fruits[0], "| last:", fruits[-1], "| length:", len(fruits))

print("\n=== 2. Changing a list (lists are mutable) ===")
fruits.append("orange")          # add to end
fruits.insert(1, "grapes")       # add at position 1
fruits[0] = "green apple"        # change one item
print("after add/change:", fruits)
fruits.remove("banana")          # remove by value
last = fruits.pop()              # remove and return last item
print("after remove/pop:", fruits, "| popped:", last)

print("\n=== 3. Slicing ===")
numbers = [10, 20, 30, 40, 50, 60]
print("numbers[1:4] :", numbers[1:4])
print("numbers[:3]  :", numbers[:3])
print("numbers[::2] :", numbers[::2])
print("reversed     :", numbers[::-1])

print("\n=== 4. Sorting and searching ===")
marks = [72, 95, 58, 88, 66]
print("sorted       :", sorted(marks))
print("high to low  :", sorted(marks, reverse=True))
print("max/min/sum  :", max(marks), min(marks), sum(marks))
print("average      :", round(sum(marks) / len(marks), 2))
print("88 in marks? :", 88 in marks, "| index of 88:", marks.index(88))

print("\n=== 5. Loops and list comprehensions ===")
for position, mark in enumerate(marks, start=1):
    print(f"  Student {position}: {mark}")
passed = [m for m in marks if m >= 60]
doubled = [m * 2 for m in marks]
print("passed (>=60):", passed)
print("doubled      :", doubled)

print("\n=== 6. Nested lists (a table) ===")
grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("middle row   :", grid[1])
print("centre value :", grid[1][1])

print("\n=== 7. Copy gotcha ===")
a = [1, 2, 3]
b = a            # same list, two names
c = a.copy()     # a real copy
a.append(4)
print("a:", a, "| b (same list):", b, "| c (copy):", c)
