import subprocess
import sys

steps = [
    ["extract.py"],
    ["load.py"],
    ["-m", "nbconvert", "--to", "notebook", "--execute", "--inplace", "visualization.ipynb"],]

for step in steps:
    print("Running:", " ".join(step))
    subprocess.run([sys.executable, *step], check=True)

print("Pipeline finished")