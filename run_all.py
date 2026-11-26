import subprocess
import sys
from pathlib import Path


TASK_FILES = (
    "task1_valid_parentheses.py",
    "task2_inorder_traversal.py",
    "task3_min_stack.py",
    "task4_queue_using_stacks.py",
    "task5_decode_string.py",
    "task6_evaluate_rpn.py",
    "task7_longest_valid_parentheses.py",
)


# Запускає кожну задачу окремо й повертає код помилки, якщо є збій.
def main():
    project_dir = Path(__file__).resolve().parent
    failed = False
    for filename in TASK_FILES:
        result = subprocess.run(
            [sys.executable, "-E", "-B", str(project_dir / filename)],
            capture_output=True,
            text=True,
        )
        if result.returncode == 0 and result.stdout.strip() == "OK":
            print(f"{filename}: OK")
        else:
            print(f"{filename}: FAIL")
            for output in (result.stdout, result.stderr):
                if output:
                    print(output.rstrip())
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
