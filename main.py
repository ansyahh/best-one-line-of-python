"""Best One Line of Python — birthday paradox, exact answer in one line.

The entry is a single line of Python that computes the exact probability
that two people in a room of 23 share a birthday: 1 minus the product of
(365 - i) / 365 for i in 0..22. No simulation, no approximation — the
closed-form answer, about 0.5073, which is why the paradox surprises:
23 strangers share a birthday more often than not.

This program writes that one line to /output/entry.txt for the judge.
"""

import os

ONE_LINER = "import math;print(1-math.prod((365-i)/365 for i in range(23)))  # birthday paradox: 23 people"


def main() -> None:
    # Fail loudly instead of shipping a line that is not valid Python.
    compile(ONE_LINER, "<entry>", "exec")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")


if __name__ == "__main__":
    main()
