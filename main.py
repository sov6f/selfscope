import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

steps = [
    ["extract.py"],
    ["load.py"],
    ["-m", "nbconvert", "--to", "notebook", "--execute", "--inplace", "transform.ipynb"],
    ["-m", "nbconvert", "--to", "notebook", "--execute", "--inplace", "visualization.ipynb"]
]

for step in steps:
    print(f"\n{'=' * 40}")
    print("Running:", " ".join(step))
    print(f"{'=' * 40}")

    try:
        subprocess.run(
            [sys.executable, *step],
            check=True,
            cwd=BASE_DIR
        )
    except subprocess.CalledProcessError as e:
        print(f"\nPipeline failed at: {' '.join(step)}")
        print(f"Exit code: {e.returncode}")
        sys.exit(e.returncode)

print("\nPipeline finished successfully!")
