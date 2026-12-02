# Pumping Lemma Demonstration

Demonstrates the Pumping Lemma proof that L = {0^n 1^n | n >= 0} is not regular, printing each step of the argument.

ICSI 409 Mini-Project (Bonus) | James Corino

## Run

Requires Python 3.6+. From the project root:

```
python main.py
```

Sample output is in `output/output.txt`. A short explanation of the argument is in `docs/explanation.md`.

## Steps

For each pumping length p (3 and 5, set in `P_VALUES`):

1. Assume L is regular with pumping length p
2. Build the witness w = 0^p 1^p and check w is in L and |w| >= p
3. Show an example split w = xyz and check |y| > 0 and |xy| <= p
4. Show y contains only 0s for every valid split
5. Pump with j = 2 to build xy^2z
6. Show xy^2z is not in L for every valid split
7. Conclude L is not regular

## Files

- `main.py`: the full program
- `output/output.txt`: saved output for p = 3 and p = 5
- `docs/explanation.md`: explanation of the pumping argument
