from cnf.grammar import Grammar


def class_example() -> Grammar:
    return Grammar(
        {"S", "Y"},  # V
        {"a", "b"},  # Σ
        {  # R
            "S": {("a", "S", "b"), ("b", "Y"), ("Y", "a")},
            "Y": {("b", "Y"), ("a", "Y"), ()},
        },
        "S",  # S
    )
