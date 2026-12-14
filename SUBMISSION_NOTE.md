# Submission note

**What I built:** A small Python project with four scripts. One tours the basic
data types and type conversion. One covers lists: adding, removing, slicing,
sorting, looping, list comprehensions and nested lists. One covers tuples:
immutability, unpacking, returning several values from a function, and using
tuples as dictionary keys. The last is a marks-tracker mini app that stores each
student as a tuple inside a list and prints averages, grades and the top student.

**What I learned:** Lists can change but tuples cannot, so I use tuples for fixed
records and lists for collections that grow. I also learned that `b = a` does not
copy a list, and that a one-item tuple needs a trailing comma.

**What I would improve:**
- Save and load student data from a file (CSV or JSON).
- Check user input so wrong marks or empty names do not crash the program.
- Use dictionaries and sets next, which I have not covered yet.
- Add automated tests with `unittest` or `pytest`.
