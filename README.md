# CNF Converter

Converts a hard-coded context-free grammar to Chomsky Normal Form, printing the grammar after each step.

ICSI 409 – Individual Mini-Project, Option 1.

## Run

Requires Python 3.10+. From the project root:

```
python main.py
```

Sample output is in `output/output.txt`.

## Steps

1. Original grammar
2. Add new start variable (if S appears on a right-hand side)
3. Remove ε-productions
4. Remove unit productions
5. Replace terminals in long productions
6. Break long productions into binary rules
7. Final grammar, checked against CNF

## Grammar format

A grammar is G = (V, Σ, R, S), defined in `grammars.py`:

```python
Grammar(
    {"S", "Y"},                                              # V
    {"a", "b"},                                              # Σ
    {                                                        # R
        "S": {("a", "S", "b"), ("b", "Y"), ("Y", "a")},
        "Y": {("b", "Y"), ("a", "Y"), ()},                   # () = ε
    },
    "S",                                                     # S
)
```

To use a different grammar, edit `class_example()` in `grammars.py`.

## Structure

```
main.py           runs all steps and prints each result
grammars.py       hard-coded input grammar
cnf/
  grammar.py      Grammar class and printing
  start.py        new start variable
  epsilon.py      ε-production removal
  unit.py         unit-production removal
  terminals.py    terminal replacement
  binarize.py     binary rule conversion
  validate.py     CNF check
output/output.txt program output
docs/             explanation
```
