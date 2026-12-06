#!/usr/bin/env python3
"""Write one line of Python that solves the Tower of Hanoi — with no def.

The line is a single physical line (174 characters). It solves the classic
4-disk Tower of Hanoi in the optimal 15 moves, using anonymous recursion:
a lambda that receives itself as its first argument, so it can call itself
without ever being given a name. No function is defined, no loop is written,
no library is imported — just a self-applying lambda, a list comprehension
in disguise, and the puzzle's own recursion:

    move n-1 disks out of the way, move the largest disk, move n-1 back.

Run the line yourself and it prints the 15-move solution, exactly as written.
"""

import os

ENTRY = """print('\\n'.join((lambda f: f(f, 4, 'A', 'C', 'B'))(lambda s, n, a, c, b: [] if n == 0 else s(s, n - 1, a, b, c) + [f'Move disk {n} from {a} to {c}'] + s(s, n - 1, b, c, a))))"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    compile(ENTRY, "<entry>", "exec")
    assert 1 <= len(ENTRY) <= 500, "ENTRY must be 1-500 characters"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
