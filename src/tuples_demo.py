"""tuples_demo.py - tuples, and how they differ from lists."""

print("=== 1. Creating tuples ===")
point = (4, 7)
rgb = (255, 128, 0)
single = (5,)            # one-item tuple needs the comma!
not_a_tuple = (5)        # this is just the number 5
print("point:", point, "| rgb:", rgb)
print("single:", single, type(single).__name__, "| (5):", not_a_tuple, type(not_a_tuple).__name__)

print("\n=== 2. Tuples are immutable ===")
try:
    point[0] = 99
except TypeError as error:
    print("Cannot change a tuple ->", error)

print("\n=== 3. Unpacking ===")
x, y = point
r, g, b = rgb
print(f"x={x}, y={y} | r={r}, g={g}, b={b}")
first, *rest = (1, 2, 3, 4)
print("first:", first, "| rest:", rest)
x, y = y, x              # swap two variables
print("after swap x, y:", x, y)

print("\n=== 4. Tuples from functions ===")
def min_max_average(values):
    return min(values), max(values), sum(values) / len(values)   # returns a tuple

low, high, avg = min_max_average([72, 95, 58, 88, 66])
print(f"low={low}, high={high}, average={avg:.1f}")

print("\n=== 5. Tuple methods and conversion ===")
colors = ("red", "blue", "red", "green")
print("count of red:", colors.count("red"), "| index of blue:", colors.index("blue"))
print("list(colors):", list(colors))
print("tuple([1, 2]):", tuple([1, 2]))

print("\n=== 6. Tuples as dictionary keys ===")
# Lists cannot be dict keys, but tuples can (they never change).
places = {(21.15, 79.09): "Nagpur", (21.46, 80.19): "Gondia"}
print("Place at (21.46, 80.19):", places[(21.46, 80.19)])

print("\n=== 7. List vs tuple ===")
print("Use a LIST for data that changes (shopping list, scores).")
print("Use a TUPLE for fixed data (coordinates, RGB colour, days of the week).")
