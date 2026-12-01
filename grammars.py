"""Hard-coded input grammars."""
from cnf.grammar import Grammar


def class_example() -> Grammar:
    """In-class grammar: S → aSb | bY | Ya, Y → bY | aY | ε."""
    return Grammar(
        {"S", "Y"},  # V
        {"a", "b"},  # Σ
        {  # R
            "S": {("a", "S", "b"), ("b", "Y"), ("Y", "a")},
            "Y": {("b", "Y"), ("a", "Y"), ()},
        },
        "S",  # S
    )
