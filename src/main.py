"""main.py - runs every demo in order (skips the interactive question)."""
import runpy, pathlib

folder = pathlib.Path(__file__).parent
for script in ["data_types.py", "lists_demo.py", "tuples_demo.py", "marks_tracker.py"]:
    print(f"\n##### {script} #####\n")
    runpy.run_path(str(folder / script), run_name="__main__")
