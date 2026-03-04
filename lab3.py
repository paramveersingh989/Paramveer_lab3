
from pathlib import Path

OUTPUT_DIR = Path("output")
ITER_FILE = OUTPUT_DIR / "fibonacci_iterative.txt"
REC_FILE = OUTPUT_DIR / "fibonacci_recursive.txt"


def write_fib_iterative(n: int = 25, filepath: Path = ITER_FILE) -> None:
    """
    Writes the first n Fibonacci numbers (starting from 0) to filepath, one per line.
    Iterative implementation.
    """
    OUTPUT_DIR.mkdir(exist_ok=True)

    a, b = 0, 1
    with filepath.open("w", encoding="utf-8") as f:
        for _ in range(n):
            f.write(f"{a}\n")
            a, b = b, a + b


def fib(k: int) -> int:
    """Return the k-th Fibonacci number (0-indexed). Recursive implementation."""
    if k < 0:
        raise ValueError("k must be >= 0")
    if k < 2:
        return k
    return fib(k - 1) + fib(k - 2)


def write_fib_recursive(n: int = 25, filepath: Path = REC_FILE) -> None:
    """
    Writes the first n Fibonacci numbers (starting from 0) to filepath, one per line.
    Recursive implementation using fib().
    """
    OUTPUT_DIR.mkdir(exist_ok=True)

    with filepath.open("w", encoding="utf-8") as f:
        for i in range(n):
            f.write(f"{fib(i)}\n")


if __name__ == "__main__":
    # For the second commit, call ONLY the recursive version.
    write_fib_recursive(25)
