[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ansyahh/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ansyahh/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# best-one-line-of-python

One line of Python that computes the exact answer to the birthday paradox,
for the [make.fun bounty "Best One Line of Python"](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875).

## The line

```python
import math;print(1-math.prod((365-i)/365 for i in range(23)))  # birthday paradox: 23 people
```

It prints `0.5072972343239857`: in a room of 23 people, two of them share a
birthday more often than not. No simulation, no approximation — the
closed-form product gives the exact probability, which is the surprise:
each factor `(365-i)/365` looks close to 1, yet multiplying 23 of them
leaves only 0.493, so the chance of a shared birthday is over half.

## The entry

`main.py` writes the line to `/output/entry.txt`. Run it with Python 3.8+
(uses only the standard library):

```sh
python3 main.py
cat /output/entry.txt
```
