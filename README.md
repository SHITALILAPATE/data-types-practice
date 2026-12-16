# Data Types, Lists, and Tuples: Practice Project

A small Python project by Shital Ilpate that practises basic data types,
lists and tuples, ending with a small marks-tracker app.

## What is inside

| File | Purpose |
|------|---------|
| `src/data_types.py` | str, int, float, bool, None, casting, string slicing, mutable vs immutable |
| `src/lists_demo.py` | create, change, slice, sort, loop, comprehensions, nested lists, copy gotcha |
| `src/tuples_demo.py` | immutability, unpacking, returning tuples, tuples as dictionary keys |
| `src/marks_tracker.py` | mini app: a list of (name, marks) tuples with averages and grades |
| `src/main.py` | runs everything in order |

## Setup (Windows, VS Code, PowerShell)

1. Install **Python 3** from https://www.python.org/downloads/
   (tick **"Add python.exe to PATH"** on the first screen).
2. Restart VS Code, open this folder, and open a terminal (Ctrl + `).
3. Check it works:
   ```powershell
   python --version
   ```
   If `python` is not found, try `py --version` and use `py` in place of `python` below.

## Run it

```powershell
python src/data_types.py
python src/lists_demo.py
python src/tuples_demo.py
python src/marks_tracker.py
python src/main.py          # everything at once
```

## Key ideas I practised

- **Data types:** `str`, `int`, `float`, `bool`, `None`, and converting between them.
- **Lists** are ordered and *mutable* (can change): `append`, `insert`, `remove`, `pop`, slicing, `sorted`.
- **Tuples** are ordered and *immutable* (cannot change): good for fixed data, unpacking, returning several values.
- A list of tuples is a simple way to store records, as in the marks tracker....
- 
